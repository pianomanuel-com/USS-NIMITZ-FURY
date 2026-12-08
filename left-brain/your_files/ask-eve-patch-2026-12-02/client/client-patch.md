# Client patch — apply to dev `client/src/App.tsx` (+ one asset)

Apply after the coordinator's rebuild lands, after the server edits in
`server/actions-askEve.patch.md`. The Talk to Eve panel is one function,
`evePanel(prefix, inDialog)`, mounted twice — `evePanel("home", false)` on
the bridge and `evePanel("tts", true)` in the TTS Room — sharing the one
`eveThread` state. **Keep it that way: one thread, shared state, in both
places. Do not split it into two panels.** The edits below keep the single
state and add reload persistence; changing rooms already does not restart
the conversation, and after this patch a reload does not either.

Asset first: copy `client/assets/eve-greeting.mp3` from this patch to
`client/src/assets/audio/eve-greeting.mp3` (same import pattern as the
other tracks in `data.ts`; `globals.d.ts` already declares `*.mp3`).

> Bitrate note: the greeting render is 128 kbps from the `tts` CLI (9.9 s,
> verified valid MP3), below the standing 320 kbps MP3 minimum for ship
> audio. Re-encode to 320 kbps or find the CLI's bitrate control before
> calling the voice wiring done — do not present the 128 kbps file as
> meeting the minimum.

## Edit 1 — thread persistence (state init)

Anchor (near the top, beside the other keys):

```ts
const TOKEN_KEY = "nf-dev-session-token";
```

Add after it:

```ts
// One Talk to Eve thread, shared across rooms AND reloads. The panel is
// mounted twice (bridge + TTS Room) off the one eveThread state; this key
// is the reload half of that promise. Cap 50 messages; old turns drop off
// the front. Tolerate the old shape (messages without source/model).
const EVE_THREAD_KEY = "nf-dev-eve-thread-v1";
const EVE_THREAD_MAX = 50;

type EveMessage = {
  role: "captain" | "eve";
  text: string;
  source?: "live" | "record";
  model?: string;
};

function readEveThread(): EveMessage[] {
  try {
    const raw = window.localStorage.getItem(EVE_THREAD_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw) as EveMessage[];
    if (!Array.isArray(parsed)) return [];
    return parsed
      .filter((m) => m && (m.role === "captain" || m.role === "eve") && typeof m.text === "string")
      .slice(-EVE_THREAD_MAX);
  } catch {
    return [];
  }
}
```

Anchor (Eve state block):

```ts
  const [eveThread, setEveThread] = useState<{ role: "captain" | "eve"; text: string }[]>([]);
```

Replace with:

```ts
  const [eveThread, setEveThread] = useState<EveMessage[]>(() => readEveThread());
```

Add beside the existing scroll effect (the `useEffect` on `[eveThread]`
that scrolls `[data-eve-thread]`):

```ts
  // Persist the one thread so a reload does not restart the conversation.
  useEffect(() => {
    try {
      window.localStorage.setItem(EVE_THREAD_KEY, JSON.stringify(eveThread.slice(-EVE_THREAD_MAX)));
    } catch {
      /* storage unavailable; the in-memory thread still stands */
    }
  }, [eveThread]);
```

## Edit 2 — locked voice (replace browser speechSynthesis)

The current `speakReply` uses `window.speechSynthesis` — a browser voice,
NOT Eve's locked voice. Replace it entirely. Anchor:

```ts
  const stopSpeaking = () => {
    try {
      window.speechSynthesis?.cancel();
    } catch {
      /* no speech engine in this browser */
    }
    setEvePresence((p) => (p === "speaking" ? "idle" : p));
  };

  // Eve speaks her replies aloud in the browser's own voice — the live
  // half of the conversation, like talking with her on a call.
  const speakReply = (text: string) => {
    ... (whole function through its closing `};`)
  };
```

Replace with:

```ts
  const eveAudioRef = useRef<HTMLAudioElement | null>(null);

  const stopSpeaking = () => {
    const audio = eveAudioRef.current;
    if (audio) {
      audio.pause();
      eveAudioRef.current = null;
    }
    setEvePresence((p) => (p === "speaking" ? "idle" : p));
  };

  // Eve speaks in her LOCKED voice only: avocado_v2:vdc_NOID87, warm
  // narrator, speed 70 — rendered server-side by the speakEve action.
  // Text always accompanies voice, so a failed render never silences the
  // answer. Autoplay may block the automatic play; the per-message
  // "Hear Eve" button always works because it is a direct tap.
  const speakReply = async (text: string) => {
    if (!voiceOn) {
      setEvePresence("idle");
      return;
    }
    try {
      const res = await api.speakEve({ token: token ?? "", text });
      if (!res.ok || !res.audioBase64) {
        setEvePresence("idle");
        return;
      }
      stopSpeaking();
      const audio = new Audio(`data:audio/mpeg;base64,${res.audioBase64}`);
      eveAudioRef.current = audio;
      audio.onended = () => setEvePresence((p) => (p === "speaking" ? "idle" : p));
      audio.onerror = () => setEvePresence((p) => (p === "speaking" ? "idle" : p));
      setEvePresence("speaking");
      await audio.play();
    } catch {
      /* render or playback failed; the written reply still stands */
      setEvePresence("idle");
    }
  };

  // The greeting is pre-rendered in the locked voice and bundled as an
  // asset — it plays on a tap, never auto-played (browsers block that).
  const playGreeting = () => {
    if (!voiceOn) return;
    stopSpeaking();
    const audio = new Audio(eveGreetingMp3);
    eveAudioRef.current = audio;
    audio.onended = () => setEvePresence((p) => (p === "speaking" ? "idle" : p));
    audio.onerror = () => setEvePresence((p) => (p === "speaking" ? "idle" : p));
    setEvePresence("speaking");
    void audio.play().catch(() => setEvePresence("idle"));
  };
```

And add the import near the other asset imports (top of the file):

```ts
import eveGreetingMp3 from "./assets/audio/eve-greeting.mp3";
```

Note: `speakReply` is now async — the existing call site
(`speakReply(res.reply)` in `askEveMut.onSuccess`) needs no change; a
floating promise is fine there. `stopSpeaking` is also called from the
sign-out effect and the voice toggle; the Audio-based version covers those.

## Edit 3 — pass history, record provenance (askEveMut)

Anchor:

```ts
  const askEveMut = useMutation({
    mutationFn: async (prompt: string) => await api.askEve({ token: token ?? "", prompt }),
    onSuccess: (res, prompt) => {
      setEveError("");
      setEveThread((t) => [
        ...t,
        { role: "captain" as const, text: prompt },
        { role: "eve" as const, text: res.reply },
      ]);
```

Replace with:

```ts
  const askEveMut = useMutation({
    mutationFn: async (prompt: string) =>
      await api.askEve({ token: token ?? "", prompt, history: eveThread }),
    onSuccess: (res, prompt) => {
      setEveError("");
      setEveThread((t) => [
        ...t,
        { role: "captain" as const, text: prompt },
        { role: "eve" as const, text: res.reply, source: res.source, model: res.model },
      ]);
```

(`history: eveThread` is the thread as it stood when the question was
asked — the new captain turn is the `prompt` itself, which the server
appends. The 20-turn server cap keeps the payload bounded.)

## Edit 4 — greeting: one greeting, one next step; no wall of options

Anchor (empty-thread placeholder inside `evePanel`):

```tsx
            {eveThread.length === 0 && (
              <div className="text-left">
                <span className="font-sans-ship block text-[0.7rem] tracking-[0.16em] text-[var(--dim)] uppercase">
                  Eve · First Officer
                </span>
                <p className="mt-1 inline-block rounded-lg border border-[var(--accent-dim)] bg-[var(--surface-alt)] px-4 py-3 text-left text-[1rem] text-[var(--accent-soft)]">
                  Welcome to the bridge, Captain. I'm right here.
                </p>
              </div>
            )}
```

Replace with:

```tsx
            {eveThread.length === 0 && (
              <div className="text-left">
                <span className="font-sans-ship block text-[0.7rem] tracking-[0.16em] text-[var(--dim)] uppercase">
                  Eve · First Officer
                </span>
                <p className="mt-1 inline-block rounded-lg border border-[var(--accent-dim)] bg-[var(--surface-alt)] px-4 py-3 text-left text-[1rem] text-[var(--accent-soft)]">
                  Welcome to the bridge, Captain. I'm right here. Ask me anything — or say find,
                  and I'll search the ship.
                </p>
                <div className="mt-2">
                  <button
                    type="button"
                    onClick={playGreeting}
                    className="btn-3d-ghost font-sans-ship min-h-11 cursor-pointer border border-[var(--accent-dim)] px-4 py-2 text-[0.8rem] tracking-[0.12em] text-[var(--accent-soft)] uppercase hover:border-[var(--accent)]"
                  >
                    Hear Eve say it
                  </button>
                </div>
              </div>
            )}
```

And delete the four suggestion chips block that follows it — the WHOLE
conditional, from its `{eveThread.length === 0 && (` opener through its
closing `)}`, i.e. the block beginning

```tsx
          {eveThread.length === 0 && (
            <div className="mb-4 flex flex-wrap gap-2" aria-label="Ideas to ask Eve">
```

and ending with the `)}` just before
`<div className="mb-2 flex flex-wrap items-center gap-4">`. (Do not delete
only from the inner `<div>` — that leaves a dangling opener and breaks
the JSX; this exact mistake was caught by typechecking the patch.) The
greeting itself carries the one next step; landing shows no wall of
options.

## Edit 5 — provenance on Eve's messages + per-message Hear Eve

Anchor (message rendering inside the thread map):

```tsx
                <span className="font-sans-ship block text-[0.7rem] tracking-[0.16em] text-[var(--dim)] uppercase">
                  {m.role === "captain" ? "Captain" : "Eve · First Officer"}
                </span>
```

Replace with:

```tsx
                <span className="font-sans-ship block text-[0.7rem] tracking-[0.16em] text-[var(--dim)] uppercase">
                  {m.role === "captain"
                    ? "Captain"
                    : m.source === "record"
                      ? "Eve · First Officer — from the ship's record"
                      : "Eve · First Officer"}
                </span>
```

And after the message `<p>…{m.text}</p>` closing tag, inside the same
`{eveThread.map(...)}` block, add for Eve's messages only:

```tsx
                {m.role === "eve" && (
                  <div className="mt-1">
                    <button
                      type="button"
                      onClick={() => void speakReply(m.text)}
                      className="font-sans-ship cursor-pointer bg-transparent px-0 py-1 text-[0.78rem] tracking-[0.12em] text-[var(--dim)] uppercase underline-offset-2 hover:text-[var(--accent)] hover:underline"
                    >
                      Hear Eve
                    </button>
                  </div>
                )}
```

The "from the ship's record" label is the honest-degradation surface: a
visitor can always tell whether Eve answered live or the model link was
down and the Bridge answered from its own data.
