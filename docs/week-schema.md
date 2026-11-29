# Week schema (pc-v81)

The plan is data. One JSON file per week, `weeks/<monday>.json` (for example `weeks/2026-11-30.json`). The app is a fixed
shell that renders any valid file. It needs no JavaScript, no build, no version bump and no test run.

## How a change reaches the phone
1. Edit or add `weeks/<monday>.json`.
2. Run `bash scripts/check-week.sh weeks/<monday>.json`. It uses the app's own validator, takes about a second and
   passes exactly when the phone will accept the file.
3. Push that file to `main`. GitHub Pages publishes it in about 30 to 60 seconds.
4. The app fetches last, this and next week from the network every time it opens or comes back to the front (three back
   and two ahead when it is first set up). A changed file shows as soon as no workout, timer, sheet or text field is open.
   The app keeps the last good copy of each week on the phone for offline use.
5. If a file is not valid JSON or fails validation, the phone ignores it, keeps the last good plan and shows
   "Plan update failed" on Today with the first error.

Logged workouts (`wo_log`) are stored separately and are never changed by a plan update. Changing a session that is
already logged changes only the plan, not the log.

## Rules
- Every key not listed in this document is an error, so a typo never passes silently.
- `week` is the Monday and must match the file name. Every date in `days` is inside that week.
- Session ids: lower case letters and digits, new every week (`up3011`, `bk3011`). Never reuse an id from another week
  or from the app's built in weeks 1 to 4. Block ids (`id`, `tid`) are unique within a session.
- Don't reorder or insert exercises in a session that already has ticked sets. Append, or use a new session id.
- Safety (hard rules): RPE 6–7 for strength, stop 2 reps short (2 RIR); no RPE 8+ and no "hard"; no breath holding;
  no head down or inverted positions; no barbell, back squat, conventional deadlift or snatch. Strength sessions say
  breathe out in `safe`.
- Effort words allowed: **easy**, **steady**, **moderate**, one word on its own, always with its RPE band: **easy RPE 3–4**,
  **steady RPE 5–6**, **moderate RPE 7**. RPE 1 to 7 is allowed. **hard** and RPE 8 or above are rejected (medical, not
  used), and so are combined words ("moderate to hard", "easy-steady"). Not "brisk" or "jog" (JOG is only a clock phase).
- No paces or speeds (no min/km, km/h, /500 m, drag factor), **except on Assault Runner lines** (pc-v82): a line that
  names the Assault Runner may show speed and pace, for example `Assault Runner 10–11 km/h · 5:30–6:00 min/km`.
- Distances in km for runs, m for rows (PM5) and carries. Rower work in Concept2 PM5 format with stroke rate in s/m.
- Every exercise id and every move name in a flow, circuit or EMOM resolves to a How-to (`ht`, or an existing one).
- Run instead blocks keep exactly the same total seconds as the block they replace.

Warnings (shown, not blocking): How-to steps over 12 words, timed blocks without an effort word, EMOM without a list.

## Top level
| Key | Required | Meaning |
|---|---|---|
| `v` | yes | always `1` |
| `week` | yes | the Monday, `YYYY-MM-DD` |
| `title`, `notes` | no | free text (title shows in Settings → Weeks) |
| `sess` | yes | sessions by id, see below |
| `days` | yes | `"YYYY-MM-DD": {"main": id, "backup": id, "quick": id}` for each day; `main` is required (use a rest session on rest days), `backup` and `quick` are optional |
| `x` | no | new exercises: `id: [display name, suggested weight text, weight range, weighted 0/1]`. Each needs `ht.<id>` |
| `ht` | no | How-to entries: `key: {q, u, s, c, m, z}` = demo search, one line summary, steps (12 words or fewer each), tips, common mistake, safety line. Key = exercise id or move name |
| `hal` | no | aliases `"other name": "ht key"` |
| `ri`, `rin`, `ris` | no | Run instead: `ri.<sessionId>.<blockId>` = a block (same total seconds); `rin.<sessionId>` = `[name, short]`; `ris.<sessionId>` = safety line |

## Session
| Key | Required | Meaning |
|---|---|---|
| `name` | yes | full name, shown as the title |
| `short` | yes | one word for the week strip (`Upper`, `Run`, `Mobility`) |
| `safe` | yes (not on rest sessions) | safety line, 160 characters max |
| `blocks` | yes | list of blocks, in order |
| `g0` | backups | `100` for a backup, `200` for a quick option (keeps their ticks apart from the main session) |
| `rest` | rest sessions | `1` |
| `quick` | no | `1` marks a quick option session |
| `intensity` | no | `"easy"` or `"moderate"` (pc-v82): a small tag on the Week row and at the top of the session. `"hard"` is rejected (not used, medical). Files without it load as before |

## Blocks
Timed blocks (`flow`, `tm`, `iv`, `core`, `emom`, `timer`) share these keys: `k`, `id` (unique), `h` (header type),
`name`, `note` (the instruction line), `small` (small print, string or list), `list` (moves for the How-to links),
`counter` (`1` on a run: walk break counter), `amrap` (`1`: as many rounds as possible). Headers: `Warm-up`, `Steady`,
`Intervals`, `Circuit × N`, `EMOM 60 s × N`, `Every 2:00 × N`, `Flow`, `Cool-down`.

### Strength (`ex`, list mode with set rows and the rest timer)
Keys: `k`, `h`, `mode` (`"sup"`), `n` (sets or rounds), `rr` (`[lo, hi]` rest seconds), `unit` (`"Set"` or `"Round"`),
`tid` (unique), `items`, and optional `note`, `fill`, `gn`. Item keys: `x` exercise id, `lab` (`A1`), `rp` reps (or
seconds / metres with `ru`), `tp` tempo (`"3011"`), `side` (`1` = each side), `ru` (`"s"` timed or `"m"` distance),
`sw` (swap text), `cue`. One item = straight sets, two = superset, three = tri-set.
```json
{"k":"ex","h":"A · Superset","mode":"sup","n":4,"rr":[60,90],"unit":"Round","tid":"u30a",
 "items":[{"x":"db-bench","lab":"A1","rp":8,"tp":"3110","cue":"20 kg each hand. Breathe out as you press."},
          {"x":"cs-row","lab":"A2","rp":10,"tp":"2011","cue":"Breathe out as you pull."}]}
```

### EMOM and Every (`emom`)
Keys: `rounds`, `win` (seconds per window: 60 for EMOM, 120 for Every 2:00), `cycle` (one label per window, the same
every round), `list` (`"Name – ×N[ each side]"`). Sides go in the label: `Single-arm press · left`, `· right`.
```json
{"k":"emom","id":"k30em","h":"EMOM 60 s × 12","name":"Kettlebell EMOM","note":"Start each minute on the beep. Steady pace, RPE 5–6.",
 "rounds":4,"win":60,"cycle":["Kettlebell swing ×12","Kettlebell goblet squat ×6","Single-arm press · left"],
 "list":["Kettlebell swing – ×12","Kettlebell goblet squat – ×6","Single-arm press – ×5 each side"]}
```

### Intervals (`iv`): rower, Assault Runner, hills, run intervals
Keys: `n` rounds, `work` and `rest` seconds (no trailing rest), `wl` work label (effort word), `rl` rest label. Put the
machine in `name`.
```json
{"k":"iv","id":"r30iv","h":"Intervals","name":"Row intervals 6 × 1:00 / 1:00","note":"Each round: 1:00 work · 1:00 rest. Moderate pace, RPE 7.",
 "small":["Work 24–26 s/m · damper 4–5."],"n":6,"work":60,"rest":60,"wl":"moderate","rl":"light paddle"}
```
```json
{"k":"iv","id":"a30iv","h":"Intervals","name":"Assault Runner 8 × 0:40 / 1:20","note":"Each round: 0:40 work · 1:20 walk. Steady pace, RPE 5–6.",
 "n":8,"work":40,"rest":80,"wl":"steady","rl":"walk"}
```

### Runs and steady pieces (`tm`)
Keys: `sec`, `phase` (`JOG`, `EASY`, `STEADY`, `WALK`, `COOL-DOWN`, `WARM-UP`). A run adds `"counter":1` and the
session adds a `fields` block, so the Actual card (distance, time, effort, feel, notes) appears.
```json
{"k":"tm","id":"r30run","h":"Steady","name":"Easy run 5 km","note":"Easy run, RPE 3–4.","sec":1800,"phase":"JOG","counter":1,
 "small":"1:00 walk break whenever needed: tap +1 walk break."}
```
A steady row: the same with `"phase":"STEADY"`, `"name":"Zone 2 row 20:00"` and a `fields` block with
`"dist":"Distance (m, from PM5)"`.

### Actual card (`fields`)
Keys: `k`, `dist` (optional label, default distance in km). `{"k":"fields"}` on a run day, `{"k":"fields","dist":"Distance (m, from PM5)"}` on a rower day.

### Flows: warm-up, cool-down, mobility (`flow`)
Keys: `moves` (`[["name", seconds], …]`, with `– each side` or `– left` / `– right` in the name), `phase` (`WARM-UP`,
`STRETCH` default, `MOBILITY`, `FLOW`), `dir` (`up` = standing last, or `down`). The app orders moves standing →
kneeling → floor and adds set-up time only on a position change.
```json
{"k":"flow","id":"u30wu","h":"Warm-up","name":"Shoulder prep","note":"No forcing.","phase":"WARM-UP",
 "moves":[["Shoulder CARs – each side",60],["Wall slides",40],["Cat-cow, slow",40]]}
```

### Circuits (`core`)
Keys: `rounds`, `moves` (`[["name", work s, set-up s, sided 0/1], …]`), `rest` between rounds, `list`.
```json
{"k":"core","id":"u30fin","h":"Circuit × 3","name":"Finisher","note":"Each round: 30–40 s per move · 30 s rest.",
 "rounds":3,"moves":[["Incline push-up",40,10,0],["Kettlebell halo",30,10,0],["Suitcase hold",30,10,1]],"rest":30,
 "list":["Incline push-up – 40 s","Kettlebell halo – 30 s (16 kg)","Suitcase hold – 30 s each side"]}
```

### Raw timer and AMRAP (`timer`)
Keys: `segs` (`[["PHASE", seconds, "label"], …]`; phases `READY`, `WORK`, `REST`, `WARM-UP`, `EASY`, `STEADY`, `JOG`,
`FLOW`, `STRETCH`, `MOBILITY`, `FINISH`, `COOL-DOWN`, `WALK`). With `"amrap":1` and a `list` it is an AMRAP: one
countdown, a +1 round button and a score at the end.
```json
{"k":"timer","id":"u30dn","h":"Steady","name":"Density block 8:00","amrap":1,"note":"Steady pace, RPE 5–6.",
 "segs":[["WORK",480,"Density block"]],"list":["Hammer curl – ×8 each side","Incline push-up – ×6","Wall slide – ×8"]}
```

### Rest day (`rest`)
Keys: `k`, `name`, `note`. The session has `"rest":1`; it may also hold an optional flow.
```json
"rest3011":{"name":"Rest day","short":"Rest","rest":1,"blocks":[{"k":"rest","name":"Rest day","note":"Walk, hydrate, sleep well."}]}
```

## Complete minimal week
```json
{"v":1,"week":"2026-11-30","title":"Week 8",
 "sess":{
  "run3011":{"name":"Easy Run 5 km","short":"Run","safe":"Conversational pace. Walk whenever you need to. Easy, RPE 3–4.",
   "blocks":[{"k":"tm","id":"r30run","h":"Steady","name":"Easy run 5 km","note":"Easy run, RPE 3–4.","sec":1800,"phase":"JOG","counter":1},{"k":"fields"}]},
  "rest3011":{"name":"Rest day","short":"Rest","rest":1,"blocks":[{"k":"rest","name":"Rest day","note":"Walk, hydrate, sleep well."}]}},
 "days":{"2026-11-30":{"main":"run3011"},"2026-12-01":{"main":"rest3011"},"2026-12-02":{"main":"rest3011"},
  "2026-12-03":{"main":"rest3011"},"2026-12-04":{"main":"rest3011"},"2026-12-05":{"main":"rest3011"},"2026-12-06":{"main":"rest3011"}}}
```
`docs/week-sample.json` is a fuller working example. The phone also accepts a week pasted in Settings → Import week
(stored on that phone only).
