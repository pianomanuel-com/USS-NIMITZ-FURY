-- CaptainsLog for SQL Server 2022 (KAN-118).
-- Same top-down order as 016_ship_captainslog.sql plus the ManuelOps
-- CREATE shapes from schema/010_mssql.sql.
-- Creates a missing table. Does not remove an existing table or its rows.
-- Run in SSMS or Azure Data Studio on the Mac when SQL Server is online.
-- Public DNS stays off. No secrets in this file.
-- After the tables exist, EXEC dbo.RebuildLinksTopDown rebuilds the projection.

IF DB_ID(N'CaptainsLog') IS NULL
  CREATE DATABASE CaptainsLog;
GO
USE CaptainsLog;
GO
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

-- ManuelOps CREATE shapes. Parents before children.
IF OBJECT_ID(N'dbo.meta', N'U') IS NULL
CREATE TABLE dbo.meta (
  [key] NVARCHAR(80) NOT NULL CONSTRAINT PK_meta PRIMARY KEY,
  [value] NVARCHAR(400) NOT NULL
);
GO
IF OBJECT_ID(N'dbo.circle', N'U') IS NULL
CREATE TABLE dbo.circle (
  circle_id CHAR(7) NOT NULL CONSTRAINT PK_circle PRIMARY KEY,
  circle_name NVARCHAR(40) NOT NULL,
  purpose NVARCHAR(400) NULL,
  resume_section NVARCHAR(40) NULL,
  primary_tools NVARCHAR(200) NULL,
  status NVARCHAR(20) NOT NULL CONSTRAINT DF_circle_status DEFAULT (N'Active'),
  notes NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.idea_card', N'U') IS NULL
CREATE TABLE dbo.idea_card (
  card_id CHAR(8) NOT NULL CONSTRAINT PK_idea_card PRIMARY KEY,
  card_title NVARCHAR(200) NOT NULL,
  circle_id CHAR(7) NOT NULL CONSTRAINT FK_card_circle REFERENCES dbo.circle(circle_id),
  resume_origin NVARCHAR(80) NULL,
  priority INT NULL,
  next_flag BIT NOT NULL CONSTRAINT DF_card_next DEFAULT (0),
  status NVARCHAR(20) NOT NULL CONSTRAINT DF_card_status DEFAULT (N'Open'),
  work_note NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.track', N'U') IS NULL
CREATE TABLE dbo.track (
  track_id CHAR(7) NOT NULL CONSTRAINT PK_track PRIMARY KEY,
  track NVARCHAR(80) NOT NULL,
  circle_id CHAR(7) NULL CONSTRAINT FK_track_circle REFERENCES dbo.circle(circle_id),
  linked_card CHAR(8) NULL CONSTRAINT FK_track_card REFERENCES dbo.idea_card(card_id),
  resume_status NVARCHAR(120) NULL,
  status_now NVARCHAR(20) NOT NULL CONSTRAINT DF_track_status DEFAULT (N'Open'),
  next_action NVARCHAR(400) NULL,
  source_file NVARCHAR(260) NULL
);
GO
IF OBJECT_ID(N'dbo.source_file', N'U') IS NULL
CREATE TABLE dbo.source_file (
  source_id CHAR(7) NOT NULL CONSTRAINT PK_source PRIMARY KEY,
  file_name NVARCHAR(260) NULL,
  kind NVARCHAR(80) NULL,
  circle_id CHAR(7) NULL CONSTRAINT FK_source_circle REFERENCES dbo.circle(circle_id),
  linked_card CHAR(8) NULL,
  pages_or_size NVARCHAR(40) NULL,
  ingest NVARCHAR(80) NULL,
  sensitivity NVARCHAR(40) NULL,
  what_it_is NVARCHAR(400) NULL,
  use_later NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.song', N'U') IS NULL
CREATE TABLE dbo.song (
  song_id CHAR(8) NOT NULL CONSTRAINT PK_song PRIMARY KEY,
  title NVARCHAR(160) NOT NULL,
  writers_or_artist NVARCHAR(200) NULL,
  bpm INT NULL,
  song_key NVARCHAR(8) NULL,
  in_filled_and_fearless BIT NOT NULL CONSTRAINT DF_song_ff DEFAULT (0),
  circle_id CHAR(7) NULL CONSTRAINT FK_song_circle REFERENCES dbo.circle(circle_id),
  notes NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.reminder', N'U') IS NULL
CREATE TABLE dbo.reminder (
  rem_id CHAR(7) NOT NULL CONSTRAINT PK_reminder PRIMARY KEY,
  title NVARCHAR(200) NOT NULL,
  when_text NVARCHAR(120) NULL,
  rrule NVARCHAR(40) NULL,
  circle_id CHAR(7) NULL CONSTRAINT FK_rem_circle REFERENCES dbo.circle(circle_id),
  linked_track CHAR(7) NULL,
  status NVARCHAR(20) NOT NULL CONSTRAINT DF_rem_status DEFAULT (N'Open'),
  note NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.change_log', N'U') IS NULL
CREATE TABLE dbo.change_log (
  id INT IDENTITY(1,1) NOT NULL CONSTRAINT PK_change_log PRIMARY KEY,
  ts DATETIME2(0) NOT NULL CONSTRAINT DF_clog_ts DEFAULT (SYSUTCDATETIME()),
  action NVARCHAR(80) NOT NULL,
  approved_by NVARCHAR(200) NULL,
  detail NVARCHAR(800) NULL
);
GO

-- Ship root, then children.
IF OBJECT_ID(N'dbo.ship', N'U') IS NULL
CREATE TABLE dbo.ship (
  ship_id NVARCHAR(40) NOT NULL CONSTRAINT PK_ship PRIMARY KEY,
  ship_name NVARCHAR(80) NOT NULL,
  repo NVARCHAR(200) NOT NULL,
  branch NVARCHAR(80) NOT NULL,
  after_commit NVARCHAR(80) NOT NULL,
  role NVARCHAR(80) NOT NULL
);
GO
IF OBJECT_ID(N'dbo.trunk', N'U') IS NULL
CREATE TABLE dbo.trunk (
  trunk_id NVARCHAR(40) NOT NULL CONSTRAINT PK_trunk PRIMARY KEY,
  ship_id NVARCHAR(40) NOT NULL CONSTRAINT FK_trunk_ship REFERENCES dbo.ship(ship_id),
  trunk_name NVARCHAR(80) NOT NULL,
  path NVARCHAR(200) NOT NULL,
  purpose NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.branch_record', N'U') IS NULL
CREATE TABLE dbo.branch_record (
  branch_name NVARCHAR(200) NOT NULL CONSTRAINT PK_branch_record PRIMARY KEY,
  ship_id NVARCHAR(40) NOT NULL CONSTRAINT FK_branch_ship REFERENCES dbo.ship(ship_id),
  role NVARCHAR(40) NOT NULL,
  note NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.repository', N'U') IS NULL
CREATE TABLE dbo.repository (
  repo_id NVARCHAR(120) NOT NULL CONSTRAINT PK_repository PRIMARY KEY,
  ship_id NVARCHAR(40) NOT NULL CONSTRAINT FK_repo_ship REFERENCES dbo.ship(ship_id),
  trunk_id NVARCHAR(40) NULL CONSTRAINT FK_repo_trunk REFERENCES dbo.trunk(trunk_id),
  name NVARCHAR(200) NOT NULL,
  source NVARCHAR(200) NULL,
  method NVARCHAR(40) NULL,
  path NVARCHAR(200) NOT NULL,
  on_branch NVARCHAR(80) NOT NULL,
  notes NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.project', N'U') IS NULL
CREATE TABLE dbo.project (
  project_id NVARCHAR(40) NOT NULL CONSTRAINT PK_project PRIMARY KEY,
  ship_id NVARCHAR(40) NOT NULL CONSTRAINT FK_project_ship REFERENCES dbo.ship(ship_id),
  owner NVARCHAR(80) NOT NULL,
  number INT NULL,
  title NVARCHAR(200) NOT NULL,
  on_branch NVARCHAR(80) NOT NULL,
  disposition NVARCHAR(400) NOT NULL
);
GO
IF OBJECT_ID(N'dbo.integration', N'U') IS NULL
CREATE TABLE dbo.integration (
  integration_id NVARCHAR(40) NOT NULL CONSTRAINT PK_integration PRIMARY KEY,
  ship_id NVARCHAR(40) NOT NULL CONSTRAINT FK_integration_ship REFERENCES dbo.ship(ship_id),
  module_name NVARCHAR(40) NOT NULL,
  base_url NVARCHAR(200) NOT NULL,
  key_env NVARCHAR(80) NOT NULL,
  default_model NVARCHAR(80) NOT NULL,
  contact NVARCHAR(120) NULL,
  models_status NVARCHAR(40) NOT NULL,
  chat_status NVARCHAR(40) NOT NULL,
  catalog_date NVARCHAR(20) NOT NULL,
  catalog NVARCHAR(400) NOT NULL,
  notes NVARCHAR(400) NULL
);
GO

-- CaptainsLog parents, then children, then associations.
IF OBJECT_ID(N'dbo.eras', N'U') IS NULL
CREATE TABLE dbo.eras (
  era_id NVARCHAR(40) NOT NULL CONSTRAINT PK_eras PRIMARY KEY,
  ship_id NVARCHAR(40) NOT NULL CONSTRAINT FK_eras_ship REFERENCES dbo.ship(ship_id),
  era_name NVARCHAR(200) NOT NULL,
  starts_on NVARCHAR(40) NULL,
  ends_on NVARCHAR(40) NULL,
  notes NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.people', N'U') IS NULL
CREATE TABLE dbo.people (
  person_id NVARCHAR(40) NOT NULL CONSTRAINT PK_people PRIMARY KEY,
  display_name NVARCHAR(200) NOT NULL,
  role NVARCHAR(80) NULL,
  notes NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.places', N'U') IS NULL
CREATE TABLE dbo.places (
  place_id NVARCHAR(40) NOT NULL CONSTRAINT PK_places PRIMARY KEY,
  place_name NVARCHAR(200) NOT NULL,
  notes NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.themes', N'U') IS NULL
CREATE TABLE dbo.themes (
  theme_id NVARCHAR(40) NOT NULL CONSTRAINT PK_themes PRIMARY KEY,
  theme_name NVARCHAR(200) NOT NULL
);
GO
IF OBJECT_ID(N'dbo.tags', N'U') IS NULL
CREATE TABLE dbo.tags (
  tag_id NVARCHAR(40) NOT NULL CONSTRAINT PK_tags PRIMARY KEY,
  tag_name NVARCHAR(80) NOT NULL CONSTRAINT UQ_tags_name UNIQUE
);
GO
IF OBJECT_ID(N'dbo.events', N'U') IS NULL
CREATE TABLE dbo.events (
  event_id NVARCHAR(40) NOT NULL CONSTRAINT PK_events PRIMARY KEY,
  era_id NVARCHAR(40) NOT NULL CONSTRAINT FK_events_era REFERENCES dbo.eras(era_id),
  event_title NVARCHAR(200) NOT NULL,
  happened_on NVARCHAR(40) NULL,
  summary NVARCHAR(800) NULL
);
GO
IF OBJECT_ID(N'dbo.photos', N'U') IS NULL
CREATE TABLE dbo.photos (
  photo_id NVARCHAR(40) NOT NULL CONSTRAINT PK_photos PRIMARY KEY,
  event_id NVARCHAR(40) NULL CONSTRAINT FK_photos_event REFERENCES dbo.events(event_id),
  place_id NVARCHAR(40) NULL CONSTRAINT FK_photos_place REFERENCES dbo.places(place_id),
  caption NVARCHAR(400) NULL,
  storage_ref NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.audio_id3', N'U') IS NULL
CREATE TABLE dbo.audio_id3 (
  audio_id NVARCHAR(40) NOT NULL CONSTRAINT PK_audio PRIMARY KEY,
  event_id NVARCHAR(40) NULL CONSTRAINT FK_audio_event REFERENCES dbo.events(event_id),
  title NVARCHAR(200) NULL,
  artist NVARCHAR(200) NULL,
  storage_ref NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.event_person', N'U') IS NULL
CREATE TABLE dbo.event_person (
  event_id NVARCHAR(40) NOT NULL CONSTRAINT FK_ep_event REFERENCES dbo.events(event_id),
  person_id NVARCHAR(40) NOT NULL CONSTRAINT FK_ep_person REFERENCES dbo.people(person_id),
  CONSTRAINT PK_event_person PRIMARY KEY (event_id, person_id)
);
GO
IF OBJECT_ID(N'dbo.event_place', N'U') IS NULL
CREATE TABLE dbo.event_place (
  event_id NVARCHAR(40) NOT NULL CONSTRAINT FK_epl_event REFERENCES dbo.events(event_id),
  place_id NVARCHAR(40) NOT NULL CONSTRAINT FK_epl_place REFERENCES dbo.places(place_id),
  CONSTRAINT PK_event_place PRIMARY KEY (event_id, place_id)
);
GO
IF OBJECT_ID(N'dbo.event_theme', N'U') IS NULL
CREATE TABLE dbo.event_theme (
  event_id NVARCHAR(40) NOT NULL CONSTRAINT FK_eth_event REFERENCES dbo.events(event_id),
  theme_id NVARCHAR(40) NOT NULL CONSTRAINT FK_eth_theme REFERENCES dbo.themes(theme_id),
  CONSTRAINT PK_event_theme PRIMARY KEY (event_id, theme_id)
);
GO
IF OBJECT_ID(N'dbo.event_tag', N'U') IS NULL
CREATE TABLE dbo.event_tag (
  event_id NVARCHAR(40) NOT NULL CONSTRAINT FK_et_event REFERENCES dbo.events(event_id),
  tag_id NVARCHAR(40) NOT NULL CONSTRAINT FK_et_tag REFERENCES dbo.tags(tag_id),
  CONSTRAINT PK_event_tag PRIMARY KEY (event_id, tag_id)
);
GO
IF OBJECT_ID(N'dbo.links', N'U') IS NULL
CREATE TABLE dbo.links (
  link_id INT IDENTITY(1,1) NOT NULL CONSTRAINT PK_links PRIMARY KEY,
  parent_table NVARCHAR(80) NOT NULL,
  parent_id NVARCHAR(200) NOT NULL,
  child_table NVARCHAR(80) NOT NULL,
  child_id NVARCHAR(200) NOT NULL,
  kind NVARCHAR(40) NOT NULL,
  origin NVARCHAR(40) NOT NULL CONSTRAINT DF_links_origin DEFAULT (N'algorithm'),
  CONSTRAINT UQ_links_edge UNIQUE (parent_table, parent_id, child_table, child_id, kind)
);
GO
IF OBJECT_ID(N'dbo.audit_events', N'U') IS NULL
CREATE TABLE dbo.audit_events (
  id INT IDENTITY(1,1) NOT NULL CONSTRAINT PK_audit PRIMARY KEY,
  ts DATETIME2(0) NOT NULL CONSTRAINT DF_audit_ts DEFAULT (SYSUTCDATETIME()),
  event NVARCHAR(80) NOT NULL,
  detail NVARCHAR(800) NULL,
  source NVARCHAR(80) NULL
);
GO
IF OBJECT_ID(N'dbo.FURY_PING_LOG', N'U') IS NULL
CREATE TABLE dbo.FURY_PING_LOG (
  id INT IDENTITY(1,1) NOT NULL CONSTRAINT PK_FURY_PING_LOG PRIMARY KEY,
  ts NVARCHAR(40) NOT NULL,
  direction NVARCHAR(20) NOT NULL,
  status NVARCHAR(20) NOT NULL,
  response_ms INT NULL,
  note NVARCHAR(400) NULL
);
GO
IF OBJECT_ID(N'dbo.FURY_PIGEON_MESSAGES', N'U') IS NULL
CREATE TABLE dbo.FURY_PIGEON_MESSAGES (
  id INT IDENTITY(1,1) NOT NULL CONSTRAINT PK_FURY_PIGEON PRIMARY KEY,
  sender NVARCHAR(80) NOT NULL,
  receiver NVARCHAR(80) NOT NULL,
  ts NVARCHAR(40) NOT NULL,
  status NVARCHAR(20) NOT NULL,
  delivery_confirmed BIT NOT NULL CONSTRAINT DF_pigeon_confirmed DEFAULT (0),
  confirmed_ts NVARCHAR(40) NULL,
  attempts INT NOT NULL CONSTRAINT DF_pigeon_attempts DEFAULT (0),
  body NVARCHAR(MAX) NOT NULL
);
GO
IF OBJECT_ID(N'dbo.FURY_CROSSTALK_LOG', N'U') IS NULL
CREATE TABLE dbo.FURY_CROSSTALK_LOG (
  id INT IDENTITY(1,1) NOT NULL CONSTRAINT PK_FURY_CROSSTALK PRIMARY KEY,
  ts NVARCHAR(40) NOT NULL,
  speaker NVARCHAR(80) NOT NULL,
  channel NVARCHAR(80) NOT NULL,
  message NVARCHAR(MAX) NOT NULL
);
GO
IF OBJECT_ID(N'dbo.FURY_VOICE_QUEUE', N'U') IS NULL
CREATE TABLE dbo.FURY_VOICE_QUEUE (
  id INT IDENTITY(1,1) NOT NULL CONSTRAINT PK_FURY_VOICE PRIMARY KEY,
  ts NVARCHAR(40) NOT NULL,
  kind NVARCHAR(40) NOT NULL,
  text NVARCHAR(MAX) NOT NULL,
  voice NVARCHAR(40) NULL,
  speed FLOAT NULL,
  volume FLOAT NULL,
  status NVARCHAR(20) NOT NULL,
  spoken_ts NVARCHAR(40) NULL
);
GO

CREATE OR ALTER PROCEDURE dbo.RebuildLinksTopDown
AS
BEGIN
  SET NOCOUNT ON;
  SET XACT_ABORT ON;
  BEGIN TRANSACTION;

  DECLARE @edges TABLE (
    parent_table NVARCHAR(80) NOT NULL,
    parent_id NVARCHAR(200) NOT NULL,
    child_table NVARCHAR(80) NOT NULL,
    child_id NVARCHAR(200) NOT NULL,
    kind NVARCHAR(40) NOT NULL
  );

  DELETE FROM dbo.links WHERE origin = N'algorithm';

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'ship', s.ship_id, N'circle', c.circle_id, N'organizes'
  FROM dbo.ship AS s
  CROSS JOIN dbo.circle AS c;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'circle', card.circle_id, N'idea_card', card.card_id, N'contains'  FROM dbo.idea_card AS card;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'circle', t.circle_id, N'track', t.track_id, N'contains'  FROM dbo.track AS t
  WHERE t.circle_id IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'idea_card', t.linked_card, N'track', t.track_id, N'contains'  FROM dbo.track AS t
  WHERE t.linked_card IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'circle', t.circle_id, N'idea_card', t.linked_card, N'associates'  FROM dbo.track AS t
  WHERE t.circle_id IS NOT NULL AND t.linked_card IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'circle', s.circle_id, N'source_file', s.source_id, N'contains'  FROM dbo.source_file AS s
  WHERE s.circle_id IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'circle', s.circle_id, N'song', s.song_id, N'contains'  FROM dbo.song AS s
  WHERE s.circle_id IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'circle', r.circle_id, N'reminder', r.rem_id, N'contains'  FROM dbo.reminder AS r
  WHERE r.circle_id IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'ship', t.ship_id, N'trunk', t.trunk_id, N'contains'  FROM dbo.trunk AS t;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'ship', b.ship_id, N'branch_record', b.branch_name, N'contains'  FROM dbo.branch_record AS b;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'ship', r.ship_id, N'repository', r.repo_id, N'contains'  FROM dbo.repository AS r;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'trunk', r.trunk_id, N'repository', r.repo_id, N'contains'  FROM dbo.repository AS r
  WHERE r.trunk_id IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'ship', p.ship_id, N'project', p.project_id, N'contains'  FROM dbo.project AS p;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'ship', i.ship_id, N'integration', i.integration_id, N'contains'  FROM dbo.integration AS i;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'ship', e.ship_id, N'eras', e.era_id, N'contains'  FROM dbo.eras AS e;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'eras', ev.era_id, N'events', ev.event_id, N'contains'  FROM dbo.events AS ev;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', ph.event_id, N'photos', ph.photo_id, N'contains'  FROM dbo.photos AS ph
  WHERE ph.event_id IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'places', ph.place_id, N'photos', ph.photo_id, N'contains'  FROM dbo.photos AS ph
  WHERE ph.place_id IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', ph.event_id, N'places', ph.place_id, N'associates'  FROM dbo.photos AS ph
  WHERE ph.event_id IS NOT NULL AND ph.place_id IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', a.event_id, N'audio_id3', a.audio_id, N'contains'  FROM dbo.audio_id3 AS a
  WHERE a.event_id IS NOT NULL;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', ep.event_id, N'event_person', ep.event_id + N'|' + ep.person_id, N'contains'  FROM dbo.event_person AS ep;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'people', ep.person_id, N'event_person', ep.event_id + N'|' + ep.person_id, N'contains'  FROM dbo.event_person AS ep;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', ep.event_id, N'people', ep.person_id, N'associates'  FROM dbo.event_person AS ep;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', ep.event_id, N'event_place', ep.event_id + N'|' + ep.place_id, N'contains'  FROM dbo.event_place AS ep;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'places', ep.place_id, N'event_place', ep.event_id + N'|' + ep.place_id, N'contains'  FROM dbo.event_place AS ep;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', ep.event_id, N'places', ep.place_id, N'associates'  FROM dbo.event_place AS ep;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', et.event_id, N'event_theme', et.event_id + N'|' + et.theme_id, N'contains'  FROM dbo.event_theme AS et;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'themes', et.theme_id, N'event_theme', et.event_id + N'|' + et.theme_id, N'contains'  FROM dbo.event_theme AS et;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', et.event_id, N'themes', et.theme_id, N'associates'  FROM dbo.event_theme AS et;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', et.event_id, N'event_tag', et.event_id + N'|' + et.tag_id, N'contains'  FROM dbo.event_tag AS et;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'tags', et.tag_id, N'event_tag', et.event_id + N'|' + et.tag_id, N'contains'  FROM dbo.event_tag AS et;

  INSERT INTO @edges (parent_table, parent_id, child_table, child_id, kind)
  SELECT N'events', et.event_id, N'tags', et.tag_id, N'associates'  FROM dbo.event_tag AS et;

  INSERT INTO dbo.links (parent_table, parent_id, child_table, child_id, kind, origin)
  SELECT DISTINCT e.parent_table, e.parent_id, e.child_table, e.child_id, e.kind, N'algorithm'
  FROM @edges AS e
  WHERE NOT EXISTS (
    SELECT 1
    FROM dbo.links AS kept
    WHERE kept.parent_table = e.parent_table
      AND kept.parent_id = e.parent_id
      AND kept.child_table = e.child_table
      AND kept.child_id = e.child_id
      AND kept.kind = e.kind
  );

  COMMIT TRANSACTION;
END
GO

-- Register META_MUSE when the ship row is already present. No key value.
IF OBJECT_ID(N'dbo.integration', N'U') IS NOT NULL
   AND EXISTS (SELECT 1 FROM dbo.ship WHERE ship_id = N'SHIP-NIMITZ')
   AND NOT EXISTS (SELECT 1 FROM dbo.integration WHERE integration_id = N'INT-META-MUSE')
BEGIN
  INSERT INTO dbo.integration (
    integration_id, ship_id, module_name, base_url, key_env,
    default_model, contact, models_status, chat_status,
    catalog_date, catalog, notes
  )
  VALUES (
    N'INT-META-MUSE',
    N'SHIP-NIMITZ',
    N'META_MUSE',
    N'https://api.meta.ai/v1',
    N'META_AI_API_KEY',
    N'muse-spark-1.3',
    N'myeve@muse.ai',
    N'verified_http_200',
    N'pending_billing',
    N'2026-12-03',
    N'muse-wonder-1.0,muse-spark-1.3,muse-spark-1.3-contributor,muse-spark-1.2,muse-spark-1.2-contributor,muse-spark-1.1,muse-ember-1.0,muse-image-1.0,muse-voice-transcribe-1.0,sam-3.1',
    N'Module left-brain/custom-connectors/META_MUSE. /v1/models verified HTTP 200 on 2026-12-03. /v1/chat/completions pending billing (HTTP 402 billing_not_configured). Key is not stored. Public DNS off.'
  );
END
GO
