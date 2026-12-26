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
│   ├── extract_backup.mjs        # Extract Auteur library backups into AuteurEnvelope JSONs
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
### Vector Film — Extras (`48`)

| Title | Clip | ScriptFlow |
| :--- | :--- | :--- |
| [Across the Counter](ScriptFlow/vector-film-extras/across-the-counter.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-across-the-counter) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Facross-the-counter.json) |
| [After the First Bridge](ScriptFlow/vector-film-extras/after-the-first-bridge.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-after-the-first-bridge) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fafter-the-first-bridge.json) |
| [Afternoon, Overheard](ScriptFlow/vector-film-extras/afternoon-overheard.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-afternoon-overheard) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fafternoon-overheard.json) |
| [Backlot Trench Rehearsal](ScriptFlow/vector-film-extras/backlot-trench-rehearsal.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-backlot-trench-rehearsal) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fbacklot-trench-rehearsal.json) |
| [Beneath the Tidal Wall](ScriptFlow/vector-film-extras/beneath-the-tidal-wall.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-beneath-the-tidal-wall) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fbeneath-the-tidal-wall.json) |
| [Catch Me If You Clay](ScriptFlow/vector-film-extras/catch-me-if-you-clay.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-catch-me-if-you-clay) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fcatch-me-if-you-clay.json) |
| [Concrete Tides](ScriptFlow/vector-film-extras/concrete-tides.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-concrete-tides) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fconcrete-tides.json) |
| [Courtyard Deluge](ScriptFlow/vector-film-extras/courtyard-deluge.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-courtyard-deluge) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fcourtyard-deluge.json) |
| [Dandelion Arbitration](ScriptFlow/vector-film-extras/dandelion-arbitration.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-dandelion-arbitration) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fdandelion-arbitration.json) |
| [Dawn Spar in the Shallows](ScriptFlow/vector-film-extras/dawn-spar-in-the-shallows.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-13-dawn-spar-in-the-shallows) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fdawn-spar-in-the-shallows.json) |
| [Double the Step](ScriptFlow/vector-film-extras/double-the-step.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-double-the-step) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fdouble-the-step.json) |
| [Dusk on the Gravel Shoulder](ScriptFlow/vector-film-extras/dusk-on-the-gravel-shoulder.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-dusk-on-the-gravel-shoulder) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fdusk-on-the-gravel-shoulder.json) |
| [Edges in the Wind](ScriptFlow/vector-film-extras/edges-in-the-wind.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-edges-in-the-wind) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fedges-in-the-wind.json) |
| [First Light, Soft Landing](ScriptFlow/vector-film-extras/first-light-soft-landing.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-first-light-soft-landing) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Ffirst-light-soft-landing.json) |
| [Five Minutes](ScriptFlow/vector-film-extras/five-minutes.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-five-minutes-01) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Ffive-minutes.json) |
| [Foreign Exchange](ScriptFlow/vector-film-extras/foreign-exchange.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-foreign-exchange) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fforeign-exchange.json) |
| [Golden Hour Scramble](ScriptFlow/vector-film-extras/golden-hour-scramble.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-golden-hour-scramble) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fgolden-hour-scramble.json) |
| [Grief on the Overcast Pier](ScriptFlow/vector-film-extras/grief-on-the-overcast-pier.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-grief-on-the-overcast-pier) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fgrief-on-the-overcast-pier.json) |
| [Halfway Up](ScriptFlow/vector-film-extras/halfway-up.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-halfway-up) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fhalfway-up.json) |
| [Honest Hands](ScriptFlow/vector-film-extras/honest-hands.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-honest-hands) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fhonest-hands.json) |
| [Inverted Cenote](ScriptFlow/vector-film-extras/inverted-cenote.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-inverted-cenote) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Finverted-cenote.json) |
| [Late Afternoon, Aegean Yazlık](ScriptFlow/vector-film-extras/late-afternoon-aegean-yazlik.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-late-afternoon-aegean-yazlik) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Flate-afternoon-aegean-yazlik.json) |
| [Margin of Error](ScriptFlow/vector-film-extras/margin-of-error.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-10-margin-of-error) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fmargin-of-error.json) |
| [Mark Khemia](ScriptFlow/vector-film-extras/mark-khemia.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-mark-khemia) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fmark-khemia.json) |
| [Museum Heist](ScriptFlow/vector-film-extras/museum-heist.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-museum-heist) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fmuseum-heist.json) |
| [No Talking, Just Funk](ScriptFlow/vector-film-extras/no-talking-just-funk.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-no-talking-just-funk) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fno-talking-just-funk.json) |
| [Nordic Detour](ScriptFlow/vector-film-extras/nordic-detour.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-nordic-detour) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fnordic-detour.json) |
| [Overheard in Amber](ScriptFlow/vector-film-extras/overheard-in-amber.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-overheard-in-amber) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Foverheard-in-amber.json) |
| [Overpass Crossfire](ScriptFlow/vector-film-extras/overpass-crossfire.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-overpass-crossfire) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Foverpass-crossfire.json) |
| [Past the Laundry Line](ScriptFlow/vector-film-extras/past-the-laundry-line.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-past-the-laundry-line) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fpast-the-laundry-line.json) |
| [Private Notation](ScriptFlow/vector-film-extras/private-notation.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-private-notation) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fprivate-notation.json) |
| [Rain Pavilion Water Duel](ScriptFlow/vector-film-extras/rain-pavilion-water-duel.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-rain-pavilion-water-duel) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Frain-pavilion-water-duel.json) |
| [Robert Khemia](ScriptFlow/vector-film-extras/robert-khemia.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-robert-khemia) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Frobert-khemia.json) |
| [Scarlet Poppies to Alpine Peaks](ScriptFlow/vector-film-extras/scarlet-poppies-to-alpine-peaks.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-scarlet-poppies-to-alpine-peaks) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fscarlet-poppies-to-alpine-peaks.json) |
| [Shattered Reservoir](ScriptFlow/vector-film-extras/shattered-reservoir.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-shattered-reservoir) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fshattered-reservoir.json) |
| [Sirens in Smoked Glass](ScriptFlow/vector-film-extras/sirens-in-smoked-glass.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-sirens-in-smoked-glass) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fsirens-in-smoked-glass.json) |
| [Six Dollars Well Saved](ScriptFlow/vector-film-extras/six-dollars-well-saved.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-six-dollars-well-saved) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fsix-dollars-well-saved.json) |
| [Sun-Soaked Ramble](ScriptFlow/vector-film-extras/sun-soaked-ramble.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-sun-soaked-ramble) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fsun-soaked-ramble.json) |
| [The Bell-Jar Containment](ScriptFlow/vector-film-extras/the-bell-jar-containment.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-the-bell-jar-containment) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fthe-bell-jar-containment.json) |
| [The Footbridge Impasse](ScriptFlow/vector-film-extras/the-footbridge-impasse.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-the-footbridge-impasse) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fthe-footbridge-impasse.json) |
| [The Ice-Ring Thread](ScriptFlow/vector-film-extras/the-ice-ring-thread.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-the-ice-ring-thread) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fthe-ice-ring-thread.json) |
| [The Meridian Vault](ScriptFlow/vector-film-extras/the-meridian-vault.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-the-meridian-vault) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fthe-meridian-vault.json) |
| [Through the Mortar Smoke](ScriptFlow/vector-film-extras/through-the-mortar-smoke.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-through-the-mortar-smoke) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fthrough-the-mortar-smoke.json) |
| [Tide & Amber](ScriptFlow/vector-film-extras/tide-amber.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-tide-amber) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Ftide-amber.json) |
| [Tidebreaker](ScriptFlow/vector-film-extras/tidebreaker.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-14-tidebreaker) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Ftidebreaker.json) |
| [Tiki-Taka Solo](ScriptFlow/vector-film-extras/tiki-taka-solo.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-tiki-taka-solo) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Ftiki-taka-solo.json) |
| [Where the Room Breaks](ScriptFlow/vector-film-extras/where-the-room-breaks.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-15-where-the-room-breaks) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fwhere-the-room-breaks.json) |
| [Worst Timing](ScriptFlow/vector-film-extras/worst-timing.json) | [Watch Clip](https://studio.taruma.my.id/?tab=extras&clip=2026-12-26-worst-timing-01) | [Open in ScriptFlow](https://scriptflow.taruma.my.id/?url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaruma%2FScriptBank%2Fmain%2FScriptFlow%2Fvector-film-extras%2Fworst-timing.json) |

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
