# ScriptBank

Public archive and raw-JSON bank for **Auteur Script (`v0.4.0`)** scene blueprints and **ScriptFlow** context packs.

Every `.json` blueprint stored here follows the portable `AuteurEnvelope` format exported by [ScriptFlow](https://scriptflow.taruma.my.id) (`schemaVersion: "0.4.0"`), so any script can be opened directly in the browser via its `raw.githubusercontent.com` URL without downloading or importing files manually.

---

## Repository Structure

```text
ScriptBank/
├── README.md                     # Overview, conventions, and auto-synced catalog
├── catalog.json                  # Clip link & title registry (user-maintained clip_url map)
├── scripts/
│   └── update_readme.py          # Zero-dependency script to refresh the README catalog
└── ScriptFlow/
    ├── *.json                    # Standalone scene blueprints & studies
    ├── vector-film-extras/       # Blueprints linked to Vector Film Extras clips (<id>.json)
    └── AgentPacks/               # Exported ScriptFlow Agent Context Packs
```

### Naming Conventions

- **`ScriptFlow/vector-film-extras/<id>.json`**: Clean kebab-case slugs matching `scriptflow_id` in Vector Film's `extras/clips.yaml` and synced directly into **Studio** (`studio.taruma.my.id`).
- **`ScriptFlow/*.json`**: Standalone sketches and pacing studies keep their original exported filenames so existing external `?url=` links stay valid.

---

## Opening a Script in ScriptFlow

ScriptFlow accepts any CORS-enabled raw JSON URL via the `?url=` query parameter:

```text
https://scriptflow.taruma.my.id/?url=<URL-encoded raw.githubusercontent.com link>
```

> Always pass the `raw.githubusercontent.com/taruma/ScriptBank/main/...` URL rather than the `github.com/.../blob/...` HTML page so ScriptFlow can fetch and load the envelope directly.

---

## Catalog

<!-- CATALOG:START -->
### Vector Film — Extras (`17`)

| Title | Clip | ScriptFlow |
| :--- | :--- | :--- |
| [Concrete Tides](ScriptFlow/vector-film-extras/concrete-tides.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-concrete-tides) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fconcrete-tides.json) |
| [Courtyard Deluge](ScriptFlow/vector-film-extras/courtyard-deluge.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-courtyard-deluge) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fcourtyard-deluge.json) |
| [Dawn Spar in the Shallows](ScriptFlow/vector-film-extras/dawn-spar-in-the-shallows.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-13-dawn-spar-in-the-shallows) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fdawn-spar-in-the-shallows.json) |
| [Edges in the Wind](ScriptFlow/vector-film-extras/edges-in-the-wind.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-edges-in-the-wind) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fedges-in-the-wind.json) |
| [Halfway Up](ScriptFlow/vector-film-extras/halfway-up.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-halfway-up) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fhalfway-up.json) |
| [Margin of Error](ScriptFlow/vector-film-extras/margin-of-error.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-10-margin-of-error) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fmargin-of-error.json) |
| [Mark Khemia](ScriptFlow/vector-film-extras/mark-khemia.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-mark-khemia) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fmark-khemia.json) |
| [No Talking, Just Funk](ScriptFlow/vector-film-extras/no-talking-just-funk.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-no-talking-just-funk) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fno-talking-just-funk.json) |
| [Overpass Crossfire](ScriptFlow/vector-film-extras/overpass-crossfire.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-overpass-crossfire) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Foverpass-crossfire.json) |
| [Rain Pavilion Water Duel](ScriptFlow/vector-film-extras/rain-pavilion-water-duel.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-rain-pavilion-water-duel) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Frain-pavilion-water-duel.json) |
| [Robert Khemia](ScriptFlow/vector-film-extras/robert-khemia.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-robert-khemia) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Frobert-khemia.json) |
| [Shattered Reservoir](ScriptFlow/vector-film-extras/shattered-reservoir.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-shattered-reservoir) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fshattered-reservoir.json) |
| [The Bell-Jar Containment](ScriptFlow/vector-film-extras/the-bell-jar-containment.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-the-bell-jar-containment) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fthe-bell-jar-containment.json) |
| [The Ice-Ring Thread](ScriptFlow/vector-film-extras/the-ice-ring-thread.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-the-ice-ring-thread) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fthe-ice-ring-thread.json) |
| [The Meridian Vault](ScriptFlow/vector-film-extras/the-meridian-vault.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-the-meridian-vault) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fthe-meridian-vault.json) |
| [Tide & Amber](ScriptFlow/vector-film-extras/tide-amber.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-tide-amber) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Ftide-amber.json) |
| [Tidebreaker](ScriptFlow/vector-film-extras/tidebreaker.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-tidebreaker) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Ftidebreaker.json) |

### Standalone Scripts (`3`)

| Title | Clip | ScriptFlow |
| :--- | :--- | :--- |
| [Aisle Four Hostage](ScriptFlow/aisle-four-hostage-20261125-182514-41f8afb9.json) | — | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Faisle-four-hostage-20261125-182514-41f8afb9.json) |
| [By the Shore Match Cut Montage](ScriptFlow/by-the-shore-match-cut-montage-20261128-030514-5fbd3856.json) | — | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fby-the-shore-match-cut-montage-20261128-030514-5fbd3856.json) |
| [Catch Me If You Clay](ScriptFlow/catch-me-if-you-clay-20261126-021556-41792c15.json) | — | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fcatch-me-if-you-clay-20261126-021556-41792c15.json) |

### Agent Packs (`1`)

| Pack | File |
| :--- | :--- |
| Auteur POV & Pacing Pack | [auteur-pov-pacing-pack.json](ScriptFlow/AgentPacks/auteur-pov-pacing-pack.json) |
<!-- CATALOG:END -->

---

## Updating the Catalog

1. Drop new `.json` exports into `ScriptFlow/` (or `ScriptFlow/vector-film-extras/`).
2. Run the catalog updater from the repo root (uses Python 3 standard library only):
   ```bash
   python scripts/update_readme.py
   ```
3. To attach or edit a clip link (`clip_url`) or custom display title (`title`), update `catalog.json` and run `python scripts/update_readme.py` again. Only the section between `<!-- CATALOG:START -->` and `<!-- CATALOG:END -->` in `README.md` is rewritten; your `clip_url` entries and custom titles in `catalog.json` are preserved.
