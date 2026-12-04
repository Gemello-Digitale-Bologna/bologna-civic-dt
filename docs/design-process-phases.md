# Process phases, views, needs and scenario comparison

Design and implementation plan for the requirements of the participatory
process (workshop "Strumento di Ingaggio Civico", requirements R0, R14, R24,
R26, R37–R45, R48, R49; co-design 16.11 and meeting 23.11.2026).

Status: draft for discussion, nothing built. Core = civic-engagement,
pack = this repository.

## 1. What is asked

| Req | In short |
|---|---|
| R14 (urgent) | The container site (which embeds our views as iframes) drives the process: phases, views, teams. |
| R37 | Informative phase: as-is model, 2D, 3D, time, heat map, key and detailed indicators. |
| R0, R38 | Listening phase: needs ("bisogni") typed and shown as speech bubbles. |
| R40 | Hard block: no new needs once co-design starts. |
| R41 | Co-design, first step: the as-is model with the needs. |
| R42 | Soft block between R41 and R43 (a change of view, not of phase). |
| R43 | Co-design: proposals (cards) placed, card palette, key indicators, legend. |
| R44 | No block between R43 and R45: cards still editable. |
| R45, R24, R26 | Simulation, conflicts seen, comparison of two scenarios (indicators together, 2D/3D side by side); conflicting cards turned on in one scenario or the other. |
| R48 | Views and the actions they offer chosen by URL. |
| R49 | Restitution: nothing editable; each table sees its own saved scenarios (not the other tables'), one at a time; the editor downloads their images. |

Decisions taken with the user (2026-11-27):

- Phases are per team and **only the manager** changes them, through the
  admin API (the container site calls it server to server, as it already does
  for teams).
- Each screen chooses its view by URL (`#view=<id>`, English ids); the
  container site's controls, outside our frame, change the fragment.
- Needs: title and free text; editors add, edit, move and delete them; they
  belong to the team (not to a scenario).
- Conflicts: visual inspection only for now (rules are another activity's);
  no automatic highlighting.
- Scenarios for R24: cards are turned on and off in the intervention list;
  saving a scenario saves only the cards turned on, after a warning. The
  selection is shared by the team and changed only in co-design; cards turned
  off are shown greyed out where feasible.
- Comparison: two scenarios of the same team, each either the current scene
  or a saved scenario.
- Images: downloaded locally (2D and 3D); the facilitator uploads them to the
  container site. The gallery is the container site's.
- Access: always with a PIN, in every phase.
- The split 3D view may be lighter than the single one.
- The manager API returns members' PINs, so that the container site can show
  them to facilitators without storing them.

## 2. The model: role, phase, view

Three independent filters:

- **Role** (exists: editor, viewer): who may change things at all.
- **Phase** (new, hard, server side, per team): which changes the server
  accepts now. A change goes through only if the role *and* the phase allow
  it.
- **View** (new, soft, per screen, from the URL): what the screen shows. A
  view can only hide; it never allows what the phase forbids.

The mechanisms are the core's, domain-agnostic ("phase", "view", "note"); the
phases, views and words are the pack's: English ids (in URLs and the API), Italian
labels ("fase", "vista", "bisogno").

## 3. Phases (hard block)

### Bologna's phases (pack)

| Phase id | Label | Editors may | Views |
|---|---|---|---|
| `information` | Informazione | nothing | `as-is` |
| `listening` | Ascolto | notes | `listening` |
| `codesign` | Co-design | interventions, scenarios | `needs`, `proposals`, `simulation`, `comparison` |
| `restitution` | Restituzione | nothing | `restitution` |
| `closed` | Chiuso | nothing | none: a closing page only |

`closed` is the end of the process (`PhaseSpec.closed`, the core's): the
team's screens show only a page saying the process is over, and come back
by themselves if the manager moves the team to another phase. Reading
through the API is still allowed, as in every phase.

The first view listed is the phase's default.

### Operations (core)

The core names the operations it can block; a phase is the set it allows:

| Operation | Routes |
|---|---|
| `notes.edit` | `POST /notes`, `PATCH /notes/{id}`, `DELETE /notes/{id}` |
| `interventions.edit` | `POST/PATCH/DELETE /interventions…`, `PATCH /interventions/{id}/enabled`, `POST /session/clear` |
| `scenarios.edit` | `POST /scenarios` (save), `POST /scenarios/{id}/load`, `DELETE /scenarios/{id}` |

Reading is never blocked by the phase. The check is a dependency next to
`access.editor`: `allowed("interventions.edit")` = editor, and the team's
phase allows it; otherwise **409** with a detail naming the phase (the
frontend then refreshes the phase; see below).

### Declaring and storing

- `DomainPack.phases: list[PhaseSpec]` (id, labels, operations, views, default
  view). Empty (the default, e.g. the rural pack): no phases, nothing
  blocked: today's behaviour.
- With teams (`pin`): `Team.phase` in `teams.json`; a new team starts in the
  pack's first phase.
- Open mechanism (local, no teams): `CIVIC_ENGAGEMENT_PHASE=<id>`; unset,
  nothing blocked. For demos and for testing phases locally.

### Changing (manager only)

- `PUT /admin/teams/{team}/phase {"phase": "codesign"}`; `PUT /admin/phase`
  for every team at once; `GET /admin/phases`: the pack's phases and views
  (for the container site's controls). `AdminTeam` gains `phase`.
- Any phase to any phase: the container site decides the order (going back
  is allowed, e.g. to fix a mistake).
- CLI: `civic-engagement-admin phase set <phase> [--team <id>]`.

### How screens follow

`GET /auth/me` and the poll `GET /session/revision` (every 3 s) return the
team's `phase`. When it changes, the screen hides what the phase no longer
allows and, if its view isn't one of the phase's, shows the phase's default
view. Nothing is lost: a change refused by the phase is answered with 409 and
the frontend says so ("La fase attuale non lo consente").

## 4. Views (soft, R48)

### What a view is (core)

A view is a named set of the core's **panels**, plus the tab it opens on
and how interventions are shown:

| Panel | What |
|---|---|
| `tab.2d`, `tab.3d`, `tab.indicators` | the tabs offered |
| `kpi` | key indicators panel |
| `thermal` | felt-temperature panel and field |
| `time` | the year slider (and the 3D time panel) |
| `legend` | map legend |
| `notes` | the needs (shown; editing also needs the phase) |
| `cards` | card palette (placing; also needs the phase) |
| `interventions` | placed-intervention list (with the on/off switches in co-design) |
| `interventionMode` | the as-is / cards / simulation switch |
| `scenarios` | scenario menu |
| `compare` | the split layout (section 7) |
| `export` | image download, editors only (section 8) |
| `savedScenarios` | the team's saved scenarios, one at a time and read-only, instead of its current scene: a picker in the top bar; everything shown (2D, 3D, indicators, felt temperature) reads the scenario chosen, never loading it; none saved, the site as it is |

`interventionMode` fixed by the view (e.g. `hidden` for the as-is views)
when the switch isn't offered.

### Bologna's views (pack)

| View | Phase | Panels | Opens on | Req |
|---|---|---|---|---|
| `as-is` | information | tabs 2D/3D/indicators, kpi, thermal, time, legend, export; interventions hidden | 2D | R37 |
| `listening` | listening | as above + notes | 2D | R0, R38 |
| `needs` | codesign | as `listening` (notes read-only by phase) | 2D | R41 |
| `proposals` | codesign | 2D, 3D, notes, cards, interventions, kpi, legend, scenarios | 2D | R43 |
| `simulation` | codesign | all tabs, notes, cards, interventions, kpi, thermal, time, legend, interventionMode, scenarios, export | 2D | R45, R24 |
| `comparison` | codesign | compare, tabs 2D/3D/indicators, kpi, time, legend, export | 2D | R26, R45 |
| `restitution` | restitution | tabs 2D/3D/indicators, kpi, thermal, time, legend, interventions (read-only), savedScenarios, export | 2D | R49 |

These are a first proposal, to be checked against the slides (21–22) and
with the facilitators; changing them is a pack edit.

### The URL contract

- The app reads `view=<id>` from the query **and** from the fragment (the
  part after `#`, which the browser never sends to the server).
- A change of the **fragment** (`…/#view=proposals`) is applied at once,
  without reloading (`hashchange`): the 3D view and its trees stay built.
- A change of the query (`?view=…`), or of the iframe's `src` otherwise, reloads
  the app: correct, but a few seconds (scene, 3D rebuild). The container
  site therefore changes only the fragment (agreed 2026-11-27).
- No `view`, or one the phase doesn't have: the phase's default view.
- The existing debug parameters stay as they are.

### Frontend work

`App.tsx` is one component whose panels are shown by scattered conditions;
each gets one `shown("kpi")`-style test combining view, role and phase. The
viewer/editor logic (`canEdit`) becomes `can("interventions.edit")`.

## 5. Needs (R0, R38)

### Model and API (core: "notes")

    Note {id, title, text, geometry (a Point), created_at, created_by, updated_by}

- `GET /notes`, `POST /notes`, `PATCH /notes/{id}` (title, text, geometry: a
  note can be moved), `DELETE /notes/{id}`; changes need `notes.edit`.
- Stored per team, apart from the interventions: `data/<site>/notes/<team>.json`.
  Not next to the session document, whose directory holds the sessions set
  aside (`sessions/<team>.<stamp>.json`, matched by prefix).
- Not part of the evaluation (no recomputation, no cache churn), nor of the
  scenarios; part of the team: its export, its deletion, its revision (a
  note changed makes the other screens refresh).
- Inside the site boundary, like the cards.

### Showing them

- 2D: a speech-bubble symbol with the title, as a **map layer** (not HTML
  markers, so that they appear in the exported images); clicking opens the
  text in the right rail; editors get edit / delete there and move by
  dragging (a "move" mode as for placing a card).
- 3D: a bubble placard with the title, built like the cards' placards
  (`three/builders/placards.ts`).
- Shown when the view has `notes`; a toggle in the legend to hide them while
  looking at the cards.
- The pack supplies the words ("Bisogno", "Aggiungi un bisogno") and the
  bubble's colour.

## 6. Turning cards on and off (R24)

- `Intervention.enabled: bool = True`; `PATCH /interventions/{id}/enabled`
  (`interventions.edit`, so co-design only).
- The scene, indicators, deferred indicators and felt-temperature fields are
  computed from the **enabled** cards only (`interventions_key` too).
- The scene still lists every card with its flag; the intervention list shows
  a switch per card, the disabled ones greyed.
- On the map, a disabled card's geometry drawn in grey, dashed, under the
  enabled ones (planned). In 3D, a grey footprint on the ground (*would
  have*; left out if it costs too much).
- Saving a scenario saves the enabled cards only; with some disabled the
  dialog warns first ("Verranno salvati solo gli interventi selezionati").
  Loading a scenario: all its cards enabled.
- The selection is the team's (server side): every screen of the team sees
  it within the poll.

## 7. Comparing two scenarios (R26, R45)

### Choosing

In `comparison`, each side picks **the current scene** or **a saved scenario**
of the team (or a site preset). Both sides are read-only: editing happens in
the other views.

### Backend (core)

- `scenario=<id>` on `GET /scene`, `/indicators/series`, `/indicators/deferred`
  and the pack's `/thermal-field`: absent = the current scene (the enabled
  cards), else the team's saved scenario or a preset.
- A saved scenario is read from the state's storage at each request: a small
  cache keyed by (team, id, saved_at) avoids an S3 read per year moved.
- Measured (2026-11-27, Piazza Dante, demo preset minus one card, 10 runs):
  an evaluation takes **1.3 s** and keeps **0.6 MiB** (peak 5 MiB). The
  evaluation cache (`CIVIC_ENGAGEMENT_EVALUATIONS`, 8) can go to 32 at no
  real cost: two scenarios per team for 5 teams, plus edits.
- The heavy part is the felt-temperature fields (~5 MB cached, a few
  hundred MB while computed, ~0.5 s each on 4 CPUs): a scenario's indicator
  series needs 7 of them (every 5 years over 30). Comparison doubles a
  team's fields: `FIELD_CACHE_SIZE` 60 → ~120 (~600 MB of 8 GiB), still
  2 at a time. To check with `localscripts/watch_memory.sh` during the
  load test.

### Indicators (frontend)

- The detailed indicators: three curves per chart (as-is, A, B), with A and B
  in two colours named after the scenarios; read-outs A and B at the chosen
  year, each with its change from the as-is, and B − A.
  `LineChart` already takes a list of series.
- The key indicators: one panel per side, under its pane.

### Split 2D and 3D (frontend)

- Two panes side by side, each with its scenario's map (or 3D view), its
  key indicators and its list of cards (read-only); one tab bar, one year
  slider, one sun setting, cameras moved together.
- Needs refactoring `App.tsx`: a `ScenarioPane` (scene fetching for a
  source, map, 3D view, overlays) used once in the other views and twice
  here; drawing cards stays in the single pane.
- 2D: two MapLibre maps, cameras synced: no known obstacle.
- 3D: two `Viewer`s, after fixing what they would share:
  - `three/workers/treeWorkerPool.ts`: one build in flight for the whole
    page; a second viewer's build cancels the first's → one in-flight build
    per viewer.
  - `three/lampLighting.ts`: lamp positions and uniforms at module level →
    per viewer (scenario B's lamps would light scenario A).
  - Textures loaded once per page are uploaded once per WebGL context: GPU
    memory up for the second view.
- Lighter in the split: no people or traffic (`life` off), fewer tree
  shadows and nearer tree thinning (the existing `treeShadows`, `treeFar`,
  `detail` settings); measured before deciding.
- Cost check before building: on the target machine, two browser windows
  tiled side by side, each on a team or scenario, with `?perf=1`, against
  one window full screen. That approximates the split's GPU cost.

## 8. Images (R49)

- An "Scarica immagine" button in 2D and 3D (panel `export`), and in
  `comparison` one for the pair (the two panes composed side by side).
  Editors only, in every view that has it (the core's rule): images are
  taken by whoever leads the table, not by the screens watching.
- 2D: the map's canvas after a fresh render (MapLibre clears its buffer
  otherwise); HTML overlays (KPI, legend) are not in it. 3D: the renderer's
  canvas right after a render.
- At screen size times the device's pixel ratio; a larger 3D image
  (rendered at 2×) later if asked.
- File name: `<site>_<team>_<scenario or "corrente">_<year>_<2d|3d>.png`.
- In an iframe, the download needs the container's `sandbox` (if any) to
  include `allow-downloads`.

## 9. The container site (R14)

### Manager API: PINs readable

Today a PIN is kept only as an HMAC and shown once. It will also be kept
**sealed**: encrypted with AES-GCM under a key derived from
`CIVIC_ENGAGEMENT_PIN_SECRET`, so that `GET /admin/teams/{team}/pins` (and
the CLI's `member pins <team>`) returns them.

- No weaker than today with the secret: the HMACs of ~10⁶ PINs, with the
  secret, are reversed by trying them all in seconds. Without the secret,
  `teams.json` still reveals no PIN.
- What changes: whoever has the manager's credentials can read the PINs
  without anyone noticing (today they can only regenerate them, which logs
  people out).
- New core dependency: `cryptography` (not hand-made encryption).
- PINs made before the change can't be recovered: regenerate them (or recreate
  the teams).
- Already true, worth knowing: a word PIN's word is kept in clear in
  `teams.json` (to keep words unique per site).

### Embedding

- Nothing forbids embedding today; `CIVIC_ENGAGEMENT_FRAME_ANCESTORS` (the
  container's origin) adds a `Content-Security-Policy: frame-ancestors`
  header to the app's pages, so that only the container can embed it.
- The token is in `localStorage`: in a third-party iframe browsers partition
  it per top site (it works; Safari may drop it after days without visits).
  One token per browser and site, as today: two different PINs in two tabs
  of the same browser collide. To test on the container site, iPads
  included.

## 10. Core and pack

| | Core | Pack |
|---|---|---|
| Phases | `PhaseSpec`, `Team.phase`, `allowed(op)`, admin routes, CLI, phase in `me` and the poll | Bologna's four phases, labels |
| Views | panels, `ViewSpec`, URL contract, gating in the UI | Bologna's seven views |
| Needs | notes store, routes, 2D layer, 3D placard | words, colour |
| Card on/off | `enabled`, route, evaluation on enabled only, list switches, greyed drawing, save warning | — |
| Comparison | `scenario=` on the routes, caches, `ScenarioPane`, split, 3 curves, 3D fixes, light mode | `scenario=` on `/thermal-field`, field cache size |
| Images | download 2D, 3D, pair | — |
| Container | sealed PINs, frame-ancestors | deployment variables, docs |

## 11. Not now

- Conflict rules and their highlighting (another activity; a pack hook
  later; the layout currently drops trees without room silently).
- A gallery in the app (the container site's).
- Access without a PIN.
- Editing in the comparison view.
- Phases following each other by themselves (time-based).

## 12. Still to confirm

1. The views' panels (section 4), against the slides and with the
   facilitators.
2. Image resolution: screen size first.
3. Greyed cards in 3D: only if cheap.
4. The team badge's button (forgets the token, back to the PIN screen):
   decided 2026-11-28, kept everywhere, called "Esci"/"Exit" and asked
   twice, in the badge itself (a browser dialog may be blocked in the
   container site's sandboxed iframe).

---

# Implementation plan

Each step: a local branch in both repos, the pack on the local core
(`python3 scripts/core.py local`); the user squashes and pushes the core, the
pack is pinned to it, then the pack is squashed and pushed. Sizes: S (≤ 1
day), M (2–3 days), L (≥ 4 days).

## Sprint A: what the container site needs (R14, urgent)

1. **Phases**, M. Core: `PhaseSpec`, `Team.phase`, `allowed()` on the
   routes, admin routes and CLI, phase in `me` and the poll,
   `CIVIC_ENGAGEMENT_PHASE` for the open mechanism; frontend: controls
   hidden by phase, 409 handled. Pack: the four phases. Tests: every
   blocked route × phase × role; a phase change seen by a second client.
2. **PINs readable**, S. Core: sealed PINs, `GET /admin/teams/{team}/pins`,
   CLI, docs (README "Teams", security note). Tests: round trip, old
   members without a sealed PIN, a regenerated PIN replaces the sealed one.
3. **Views and URL**, M. Core: panels, `ViewSpec`, `view` from query and
   fragment, `hashchange`, fallback to the phase's default; each panel
   gated. Pack: the seven views. Tests: frontend unit tests on view
   resolution; screenshots of each view (headless) for the facilitators.
4. **Rehearsal page**, S–M (added 2026-11-27). For user tests before the
   container site exists: `/rehearsal.html`, a strip with the team's phases
   and the phase's views over the app in an iframe, changing only
   `#view=`. The team's editor moves its own team's phase, only with
   `CIVIC_ENGAGEMENT_REHEARSAL=1` (off by default: in the real process the
   phases stay the manager's); viewers get the views only. Tests: the
   route with the flag off, by a viewer, by an editor of another team.
5. **Embedding**, S, postponed until the container site is available.
   Core: `CIVIC_ENGAGEMENT_FRAME_ANCESTORS`. Pack: deploy script and docs.
   Check: the app in the container site's iframe (user): the PIN asked
   again there (storage partitioned per top-level site), `#view=` live,
   `allow-downloads` if sandboxed.

At the end of sprint A, phases and views can be driven (by the container
site, or the rehearsal page) and PINs shown: the process runs with today's
features.

## Sprint B: needs, selection, images

6. **Needs**, M. Core: notes store and routes, 2D layer, edit/move/delete,
   3D placards, export and team deletion. Pack: words. Tests: store
   (move, delete, persistence, set-aside files untouched), phase blocks.
7. **Cards on and off**, M. Core: `enabled`, route, evaluation and cache
   key on enabled cards, list switches, 2D greyed drawing, save warning and
   filter. Pack: `/thermal-field` and deferred indicators on enabled cards
   (through the core's list). Tests: evaluation equals the enabled subset;
   a replant turned off brings the stump back.
8. **Image download**, S. Core: 2D and 3D buttons, file names. Check:
   images from an iframe with `sandbox="… allow-downloads"`.

## Sprint C: comparison

9. **Backend for a second scenario**, S. Core: `scenario=` on scene,
   series, deferred; saved-scenario cache; `EVALUATIONS` 32. Pack:
   `scenario=` on `/thermal-field`, `FIELD_CACHE_SIZE` ~120. Measure:
   memory with 5 teams comparing (watch_memory.sh).
10. **Three curves**, S. Core: `IndicatorsView` with A and B.
11. **Split 2D**, L. Core: `ScenarioPane` out of `App.tsx`, `comparison`
    layout, synced cameras, KPI per pane, pair image.
12. **Split 3D**, L. First the user's two-window fps test; then the tree
    pool per viewer, lamps per viewer, light mode, synced cameras; measure
    with `measure-3d.mjs` single vs split.

Dependencies: 3 needs 1; 4 needs 1 and 3; 6 and 7 need 1 (their
operations); 11 needs 9; 12 needs 11 and the fps test. Steps 10 and 11 can
start with 2D only and the 3D tab disabled in `comparison` until step 12.
