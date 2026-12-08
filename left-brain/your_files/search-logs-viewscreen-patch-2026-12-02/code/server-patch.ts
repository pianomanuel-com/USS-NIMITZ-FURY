/* ------------------------------------------------------------------
   Server patch for uss-nimitz-fury-dev-server (dev only).
   Apply to server/src/schema.ts and server/src/actions.ts, then run
   the space's own migration flow for the two new tables. Do NOT
   hand-edit app.db, and do NOT touch V3: the runtime query log lives
   in the dev-server's own app.db (its own session/log store), and
   V3's dbmgmt_search_log stays at 0 rows until the live MSSQL replay
   (USS-1437). Visitor drafts land in log_drafts here — never in
   shiplog_entries, never in V3, never Published without the Captain.

   New tables:
   - search_log  — append-only query log (QueryText, ResultCount,
     TopResult, ModelUsed or 'plain-match'), mirroring the slim design
     §4.3 in the dev-server's own store
   - log_drafts  — visitor notes Eve holds for the Captain's tap;
     status is always 'Draft' on insert; there is no publish path here
   ------------------------------------------------------------------ */

/* ---- 1. Append to server/src/schema.ts (after externalSendRequests) ---- */

export const searchLog = sqliteTable("search_log", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  queryText: text("query_text").notNull(),
  queryNormalized: text("query_normalized").notNull(),
  resultCount: integer("result_count").notNull(),
  topResult: text("top_result"),
  modelUsed: text("model_used"),
  createdAt: integer("created_at", { mode: "timestamp_ms" })
    .notNull()
    .$defaultFn(() => new Date()),
});

export const logDrafts = sqliteTable("log_drafts", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  sessionId: integer("session_id"),
  visitorName: text("visitor_name"),
  noteText: text("note_text").notNull(),
  status: text("status", { enum: ["Draft"] }).notNull().default("Draft"),
  createdAt: integer("created_at", { mode: "timestamp_ms" })
    .notNull()
    .$defaultFn(() => new Date()),
});

/* ---- 2. Append to server/src/actions.ts (inside `export const Actions`,
         after confirmExternalSend; add the response schemas beside the
         other hoisted response schemas) ---- */

/* Response schemas (hoist with the others near the top of actions.ts): */

const logSearchQueryResponse = z.object({ logged: z.literal(true) });

const submitLogDraftResponse = z.object({
  held: z.literal(true),
  draftId: z.number(),
});

const interpretSearchQueryResponse = z.object({ keywords: z.string() });

/* Actions (add inside `export const Actions = { ... }`): */

logSearchQuery: defineAction({
  description:
    "Appends one search query to the dev-server's own query log (its own app.db table search_log — NOT the V3 staging table dbmgmt_search_log, which stays untouched until the live MSSQL replay). Records the raw query, the normalized query, how many results came back, the top result, and which model route interpreted it ('plain-match' when none did). Fire-and-forget from the client: a logging failure must never fail a search.",
  request: z.object({
    queryText: z.string().trim().min(1).max(512),
    queryNormalized: z.string().trim().min(1).max(512),
    resultCount: z.number().int().min(0).max(10),
    topResult: z.string().max(512).nullable(),
    modelUsed: z.string().max(128).nullable(),
  }),
  response: logSearchQueryResponse,
  async handler(ctx, args): Promise<z.infer<typeof logSearchQueryResponse>> {
    const db = ctx.db<typeof schema>();
    await db.insert(schema.searchLog).values({
      queryText: args.queryText,
      queryNormalized: args.queryNormalized,
      resultCount: args.resultCount,
      topResult: args.topResult,
      modelUsed: args.modelUsed ?? "plain-match",
    });
    return { logged: true };
  },
}),

submitLogDraft: defineAction({
  description:
    "Holds a visitor's note as a Draft for the Captain's tap. The note is stored in the dev-server's own log_drafts table with status Draft; it is NOT inserted into the ship's log, NOT published, and NOT written to V3. Only the Captain (or Eve on his explicit order) moves a draft into the log.",
  request: z.object({
    token: z.string().min(1).max(200).optional(),
    visitorName: z.string().trim().max(120).default(""),
    note: z.string().trim().min(1).max(2000),
  }),
  response: submitLogDraftResponse,
  async handler(ctx, args): Promise<z.infer<typeof submitLogDraftResponse>> {
    const db = ctx.db<typeof schema>();
    let sessionId: number | null = null;
    if (args.token) {
      const session = await findSession(ctx, args.token);
      sessionId = session ? session.id : null;
    }
    const result = await db
      .insert(schema.logDrafts)
      .values({
        sessionId,
        visitorName: args.visitorName || null,
        noteText: args.note,
        status: "Draft",
      })
      .returning({ id: schema.logDrafts.id });
    const inserted = result[0];
    if (!inserted) {
      throw new Error("submitLogDraft: insert returned no rows");
    }
    ctx.invalidateQueries();
    return { held: true, draftId: inserted.id };
  },
}),

interpretSearchQuery: defineAction({
  description:
    "OPTIONAL, OFF BY DEFAULT on the client (SEARCH_INTERPRETATION_ENABLED = false): asks the free-model route to interpret a search phrase into 1-4 lowercase keywords (e.g. 'the SQA years' -> 'sqa career'). It NEVER rewrites results — the keywords are fed back into the same plain tier matching. Leave it off while usage is capped; the bar works fully on plain matching.",
  request: z.object({ query: z.string().trim().min(1).max(200) }),
  response: interpretSearchQueryResponse,
  async handler(ctx, args): Promise<z.infer<typeof interpretSearchQueryResponse>> {
    const result = await ctx.inference.complete(args.query, {
      system:
        "You rewrite a visitor's search phrase for a small on-board index. Reply with ONLY a JSON object {\"keywords\": \"...\"} holding 1 to 4 lowercase keywords, no other text. Never invent a title, name, or fact; only compress what the visitor asked into search words. Examples: 'the SQA years' -> {\"keywords\": \"sqa career\"}; 'mira' -> {\"keywords\": \"mira\"}.",
      schema: z.object({ keywords: z.string() }),
    });
    return { keywords: result.keywords.trim().toLowerCase().replace(/\s+/g, " ").slice(0, 200) };
  },
}),
