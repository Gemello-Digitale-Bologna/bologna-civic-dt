# bologna-civic-dt — the urban pack of the Civic Engagement framework

Building on [Civic Digital Twins](https://github.com/fbk-most/civic-digital-twins),
the Civic Engagement framework supports the interactive co-design and visual
exploration of simulated scenarios. Its goal is to define visual metaphors
able to "speak" to non-experts too, making citizens and stakeholders
co-authors of urban transformations.

This pack brings it to urban public space, and to its transformation with
nature-based solutions. Teams of citizens and stakeholders work on a real
square, on a 2D map and a 3D view, through the phases of a participatory
process: they learn about the square as it is, collect their needs on it,
propose interventions as cards (plant trees, make the ground permeable, add
a fountain, a pergola, a playground, ...), and the scene and a set of
indicators (green and permeable surface, felt temperature and heat stress,
CO₂, walkability, safety, inclusion, costs, use of space) update
immediately, over the 30 years the model simulates. Scenarios are saved,
compared side by side, and given back to the participants at the end. It
started as the digital counterpart of a paper-based method, where citizens
place the same cards on a printed map.

This is the **urban pack**, and the app: it's built on the core,
[civic-engagement](https://github.com/fbk-most/civic-engagement), which
holds what every domain shares (the API, sessions and scenarios, the 2D map
and the 3D view). The pack holds the urban domain: sites, cards, model,
indicators, ingestion and data.

| | |
| --- | --- |
| `bologna_civic_dt/` | the backend: the pack (`pack.py`), sites, cards, model, indicators, felt temperature, ingestion |
| `frontend/` | the app: the pack's side of the interface (`src/pack.ts`), built on the core's |
| `data/<site>/` | each site's baseline, terrain grid and scenarios (and its session) |
| `tests/` | the pack's tests |
| `docs/` | the model guide (`model.md`), the card catalogue (`card-catalogue.md`), the process's phases and views (`design-process-phases.md`), the deployment on DigitalHub (`deploy-digitalhub.md`) and a demo storyline (`demo-utopia.md`) |

The sites (see `bologna_civic_dt/sites.py`): Piazza Dante, Utopia — an
imaginary city, built on the data of Piazza Dante in Trento — and Piazza
XX Settembre, Bologna. The app supports one active site per process —
switch sites by relaunching with `CIVIC_ENGAGEMENT_SITE=<site_id>` (defaults
to `piazza_dante`), not live in-session.

## Status

Early development, past the proof of concept: teams, PINs, the phases of
the process and the deployment on the DigitalHub platform
(`docs/deploy-digitalhub.md`) are in place for participatory processes on
real sites. The model's values are indicative, not calibrated
(`bologna_civic_dt/parameters.py`, `docs/card-catalogue.md`): to be checked
with domain experts. What's still to do is in `TODO.md` (and in the
core's).

## The core

The pack is built on a specific commit of the core, for both the backend
(`pyproject.toml`) and the app (`frontend/package.json`), fetched from its
public repository on GitHub when installing. To move to another commit of
the core:

```bash
python3 scripts/core.py <commit>
```

With `python3`, not `uv run`: uv would first install the project, which a
broken pin stops. If the installs fail (a commit that doesn't exist, say),
the script goes back to the previous core.

To develop the core and the pack together, point the pack at a local
checkout of the core (beside this one by default), and back to a commit
before pushing:

```bash
python3 scripts/core.py local [../civic-engagement]
```

The app's dev server then serves the core's sources from that checkout, and
reloads with their changes; the typecheck reads npm's copy, refreshed by
running the script again. Commits with a local core are fine on a local
branch, but not on GitHub: a git hook refuses to push them,
`cp scripts/pre-push .git/hooks/`. Pin a commit of the core before pushing,
e.g. in the commit that squashes the branch into `main`.

## Backend

Python 3.12, managed with [uv](https://docs.astral.sh/uv/). From the
repository's root, which holds `data/`:

```bash
uv sync

# One-off: fetch OSM data for the active site and build the baseline
# (CIVIC_ENGAGEMENT_SITE selects the site; defaults to piazza_dante).
# From an Overpass server, overpass-api.de: its errors are tried again
# twice; if it's down, another: OVERPASS_URL=https://overpass.kumi.systems/api.
# What was fetched is cached (cache/): a re-run picks up where it stopped.
uv run python -m bologna_civic_dt.ingestion.build_baseline

# Run the API
uv run uvicorn bologna_civic_dt.main:app --reload
# Or, for the other site:
CIVIC_ENGAGEMENT_SITE=piazza_xx_settembre uv run uvicorn bologna_civic_dt.main:app --reload

# Start from a saved scenario instead of the last session (see the core's README)
CIVIC_ENGAGEMENT_SCENARIO=demo uv run uvicorn bologna_civic_dt.main:app

# Tests
uv run pytest
```

Piazza Dante has **terrain**, from the 2014 LiDAR DTM; Piazza XX Settembre
is flat, for now:

```bash
uv run python -m bologna_civic_dt.ingestion.build_terrain --dtm data/piazza_dante/lidar/dtm.asc
```

The grid is shaped under the baseline's streets and paths, level across
and smooth along: build the baseline first.

The models behind the indicators and the felt temperature still take the
ground as flat: the terrain only changes what the 3D view shows.

The model — tree growth, and the indicators computed over the 30-year
horizon — is a [civic-digital-twins](https://github.com/fbk-most/civic-digital-twins)
model (a dependency installed by uv), in `bologna_civic_dt/`. The backend
evaluates it once per set of interventions, for every year at once, and
serves the scene and the indicators for the year asked. `docs/model.md`
explains the approach.

Felt temperature is a second model (`bologna_civic_dt/thermal_field.py`):
a 1 m grid over the site, hour by hour through one day, from the shade of
buildings, trees and pergolas (real sun position for the date), the ground's
surface and a typical day's air temperature for Trento, warming over the
years by a climate assumption (a summer like 2022 becomes the usual one in
ten years, see `CLIMATE_WARMING_C`). It is evaluated on
demand — `GET /api/thermal-field?t=&month=&day=` (with `scenario=<id>`, a
saved scenario's field instead of the current scene's, to compare two) —
and its values at a
reference moment (21 June, 11:00) are the thermal indicators. A cheap,
uncalibrated proxy: see `parameters.py`.

Like the scene and its indicators, the field is computed from the cards
turned on only (a card turned off in `codesign` stays listed, grey on the
map; a replant turned off leaves the original tree, or its stump, as it
was).

`tests/test_reference.py` checks that what the backend serves is unchanged
against outputs recorded in `tests/fixtures/reference/`, for both sites. It
is temporary: it guards the restructuring of the model and goes once that is
over. When a change is meant to alter the numbers, re-record the reference
with `CIVIC_ENGAGEMENT_SITE=<site_id> uv run python tests/reference/capture.py`
(once per site) and review the differences before committing.

## Frontend

The app, in `frontend/`:

```bash
cd frontend
npm ci            # installs what package-lock.json says, and leaves it as it is
npm run dev       # http://localhost:5173, proxies /api to the backend on :8000
npm run typecheck && npm run lint
```

`npm install` is for changing the dependencies, with npm 11.11 or later
(`package.json`'s `devEngines`; an older one warns): an older npm rewrites
`package-lock.json` without the native packages' `libc`, a change for
nothing.

For workshops, demos and performance measurements, use the production build
(see the core's README for why):

```bash
npm run build && npm run preview   # http://localhost:4173, same proxy
```

The interface, the 3D view and the URL parameters are the core's: see its
README.

If the ports are taken: the backend's is uvicorn's `--port`, the app's is
Vite's, and `CIVIC_ENGAGEMENT_BACKEND` tells the app where the backend is
(for both `dev` and `preview`):

```bash
uv run uvicorn bologna_civic_dt.main:app --reload --port 8010
cd frontend && CIVIC_ENGAGEMENT_BACKEND=http://localhost:8010 npm run dev -- --port 5180
```

## Teams

By default the app has one shared scene and no login, as above. With
`CIVIC_ENGAGEMENT_AUTH=pin`, several teams work on the same site, each
member entering with a PIN that says the team and the role (editor or
viewer), set up by a manager with `civic-engagement-admin`: see the core's
README, "Teams". This pack's PINs are an Italian word and three digits,
`gabbiano515` (`bologna_civic_dt/pins.py`, the words in
`bologna_civic_dt/words_it.txt`).

Each team is in a phase of the process (`bologna_civic_dt/phases.py`):
`information` and `restitution`, nothing to change; `listening`, the needs;
`codesign`, cards and scenarios; `closed`, the end: the screens show only a
closing page. A new team starts in `information`; the
manager moves it on (`civic-engagement-admin phase set <phase> [--team
<team>]`, or the core's admin API). Without teams,
`CIVIC_ENGAGEMENT_PHASE=<phase>` tries one locally. Each phase has its
views (`bologna_civic_dt/views.py`: `as-is`, `listening`, `needs`,
`proposals`, `simulation`, `comparison`, `restitution`), what a screen shows;
`#view=<id>` in the app's URL picks one of the phase's, at once, without
reloading (the core's README, "Teams"). The needs are the core's notes:
a title and a text at a point of the site, a speech bubble on the map and
in 3D, written in `listening` and read in the views that show them
(`listening`, `needs`, `proposals`, `simulation`); their panel, on the
left, adds them and hides them on one screen. For user tests before the
container site exists, `rehearsal.html` stands in for it: the app framed
below a strip with the team's phases (an editor moves them) and the
phase's views; it needs `CIVIC_ENGAGEMENT_REHEARSAL=1`, which lets editors
change their own team's phase, so never for the real process.

To try it locally: the backend with teams, the app as usual, then a team
with an editor and its viewers.

```bash
# The backend (the state in a directory of its own, not data/<site>/)
CIVIC_ENGAGEMENT_AUTH=pin CIVIC_ENGAGEMENT_STATE=/tmp/teams-state \
CIVIC_ENGAGEMENT_PIN_SECRET=local-secret-0123456789 \
CIVIC_ENGAGEMENT_MANAGER_USER=manager CIVIC_ENGAGEMENT_MANAGER_PASSWORD=local-password \
  uv run uvicorn bologna_civic_dt.main:app --reload

# The app: http://localhost:5173, on the PIN screen
cd frontend && npm run dev

# A team, as the manager
export CIVIC_ENGAGEMENT_ADMIN_URL=http://localhost:8000 \
  CIVIC_ENGAGEMENT_MANAGER_USER=manager CIVIC_ENGAGEMENT_MANAGER_PASSWORD=local-password
uv run civic-engagement-admin team create "Tavolo 1"
uv run civic-engagement-admin member add tavolo-1 "Anna" --editor   # prints Anna's PIN
uv run civic-engagement-admin member add tavolo-1 --viewers         # the viewers' PIN
uv run civic-engagement-admin member pins tavolo-1                  # the team's PINs again
uv run civic-engagement-admin --help
```

To rehearse, start the backend with `CIVIC_ENGAGEMENT_REHEARSAL=1` as well
and open http://localhost:5173/rehearsal.html: the editor's PIN in the
frame, then the phases and views from the strip.

The PIN secret must stay the same across restarts: another one makes every
PIN and every open window's token invalid. The manager's password: 12
characters or more.

Wrong PINs make the next attempts wait, beyond 60 a minute across the
site. `CIVIC_ENGAGEMENT_TRUSTED_PROXY` stays unset here: through Vite's
proxy, or Docker's port forwarding, every browser seems to come from the
same address, and a limit per address would hold everyone up for one
person's typos (the core's README, "Teams"). Should it happen anyway,
`uv run civic-engagement-admin throttle reset`.

## Container

The app in one container (the `Dockerfile`): the API and the built
frontend on port 8080, as a non-root user. With podman, or docker alike:

```bash
podman build -t bologna-civic-dt .
podman run --rm -p 8080:8080 bologna-civic-dt    # http://127.0.0.1:8080
podman run --rm -p 8080:8080 -e CIVIC_ENGAGEMENT_SITE=piazza_xx_settembre bologna-civic-dt
```

`127.0.0.1` rather than `localhost`: rootless podman forwards IPv4 only,
and `localhost` may go to IPv6 first. The session lives in the container
(in `/tmp`) and goes with it. The image
has the baselines and terrain grids, not the rasters they were built from.

The build fetches the core at the commit the pack pins. With a local core
(`scripts/core.py local`), both pins point at `/civic-engagement` inside the
build: mount the checkout there.

```bash
podman build --security-opt label=disable \
  -v "$(realpath ../civic-engagement)":/civic-engagement:ro -t bologna-civic-dt .
```

A tag `v<version>` publishes the image on GitHub's registry,
`ghcr.io/gemello-digitale-bologna/bologna-civic-dt:<version>`
(`.github/workflows/image.yml`); run by hand on a branch (Actions → Image →
Run workflow), the workflow publishes it as `:sha-<commit>`. Deploying it on
the DigitalHub platform: `docs/deploy-digitalhub.md` and
`scripts/deploy_digitalhub.py`.

For an experiment, without a commit or a tag, build and push from here — a
token with `write:packages` as the password — under a tag of its own,
`exp-<name>` (with a local core, the build mounts it, as above):

```bash
podman build -t ghcr.io/gemello-digitale-bologna/bologna-civic-dt:exp-20261025a .
podman login ghcr.io -u <github-user>
podman push ghcr.io/gemello-digitale-bologna/bologna-civic-dt:exp-20261025a
```

Such an image holds whatever the working copy (and a local core) held:
nothing in the repository says what. Fine to try things out, not for a
workshop. Each experiment a new tag: the platform pulls an image only if
its node doesn't have that tag yet (or deploy with `--pull-always`).

## Licence and data sources

The code is released under the [Apache License 2.0](LICENSE).

The site baselines (`data/*/baseline.json`) and Piazza Dante's terrain grid
are derived from third-party data:

- **OpenStreetMap**: buildings, streets, paths, trees, street furniture and
  ground covers. © OpenStreetMap contributors, available under the
  [Open Database License](https://www.openstreetmap.org/copyright).
- **Provincia autonoma di Trento**: the terrain, building heights and roof
  shapes for Piazza Dante from the 2014 LiDAR survey, and roof colours from
  the 2015 orthophoto. The source rasters are not in the repository: the
  baseline's build reads them from `data/piazza_dante/lidar/dbm.asc` and
  `dtm.asc`, and `data/piazza_dante/ortofoto/site.png` and `site.json`, and
  without them builds the buildings from OSM alone (see the core's
  `civic_engagement/ingestion/lidar.py` and `ortofoto.py`).
