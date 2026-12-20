# Programme – Week 11 (Mon 21 – Sun 27 Dec 2026) · live data (pc-v81) · v1 draft

`weeks/2026-12-21.json`, built by the Health & Fitness bot on Sun 20 Dec. Plan data only. Generator: gen_w11.py (not committed).
Status: waiting for James's approval before it goes to main (his rule from 4 Dec).

**Data.** No new History export since 23 Nov, so loads use double progression in the cues (all sets at the top of the
range → +2 kg, otherwise same weight and chase reps). The app's own weight suggestion still applies. Echo results still
pending: RPE 7 cap and all medical limits stay. Left shoulder: no update, so still no overhead pressing, pullovers, halos
or windmills; vertical pull stays the half kneeling single arm cable pulldown (band at home). Cabergoline precautions stay
(not named in the app): sip water line, get up slowly on floor work, no fast floor-to-standing moves, floor work grouped
at the end of Thursday, flows finish standing (`dir: up`).

**Christmas week.** Friday 25 Dec already falls on the natural Recovery day (rest or optional 10 min Christmas morning
flow, plus an easy walk backup). Mon–Thu and Sat–Sun keep the full structure without needing extra gym days.

| Day | Session | Quality? | Key work | ≈ min |
|---|---|---|---|---|
| Mon 21 | Upper Strength · Bench + Pull | yes | A ×4: dumbbell bench 6–8 @3011 + half kneeling single arm cable pulldown 10 each side @2111. B ×4: chest supported row 8–10 @3011 + incline bench dumbbell curl 10–12 @3011. EMOM 60 s × 10: hands elevated push up ×12 / band pull apart ×15 | 46 |
| Tue 22 | Repeat Run · 5 × 4:00 | yes (run) | 10 min easy, strides 4 × 0:20, repeats 5 × 4:00 moderate / 2:00 gentle run or walk, 8 min easy (≈ 8.5 km). Assault Runner repeat 11.5–12 km/h | 53 |
| Wed 23 | Easy Run 5 km · Cadence Check | – | running drills warm-up, 30 min easy with two 20 s cadence checks | 35 |
| Thu 24 | Lower Strength · Squat + Hinge | moderate | 5-move morning flow. A ×4: goblet squat 8–10 @3011 + kettlebell around the world 8 each way (16 kg). B ×4: dumbbell RDL 8–10 @3011 + suitcase march 10 each side (16 kg). C ×2: dumbbell lateral lunge 8 each side + hamstring bridge walkout 6 | 43 |
| Fri 25 | Recovery · Christmas Morning Flow | – | Christmas Day rest, or optional 10 min flow before breakfast | 10 |
| Sat 26 | Full Body Conditioning · Boxing Day Bell EMOM | yes | 5-move morning flow. EMOM 60 s × 16 (16 kg): Russian swing ×15, single arm row ×8 left, single arm row ×8 right, goblet squat ×8. 15 min steady run (≈ 2.5–3 km) | 37 |
| Sun 27 | Long Run 9 km · 60 Min Milestone | – | 60 min easy (up from 58), hitting the 60-minute milestone | 66 |

**New vs week 10.**
- Run quality rotates fartlek (wk 10) → controlled repeats (wk 11: 5 × 4:00 / 2:00, 20 min moderate total), completing Nick
  Bare's tempo / fartlek / repeats rotation.
- Anchors stay for week 4 of the 6-week block (bench, pulldown, chest supported row, goblet squat, RDL) with crisp 3011
  tempos on bench, row, squat and RDL, and a 2111 bottom squeeze on pulldown.
- New accessories: incline bench dumbbell curl, band pull apart, kettlebell around the world, dumbbell lateral lunge,
  hamstring bridge walkout; suitcase march returns paired with RDL.
- Standing/bench-only finishers on both Monday (EMOM 10) and Saturday (Boxing Day Bell EMOM 16 + 15 min steady run) —
  zero fast floor transitions.
- Wednesday easy run moves from "quiet feet" to a "cadence check" hook; Sunday hits the 60-minute long run milestone.

**Hard sessions:** Mon (upper strength + EMOM), Tue (5 × 4:00 repeats), Sat (Boxing Day Bell EMOM + steady run). All
capped at moderate, RPE 7.

## Week 12 plan
Final week (or week 5) of this anchor block, progressing from James's next History export. Rotate run quality back to
tempo or hill repeats; hold long run at 60 min or step to 62 min. Revisit the RPE cap once the echo result is back and
overhead work after a shoulder update.

**Checks (20 Dec).** `scripts/check-week.sh` passes (normal and isolated: 14 sessions, 7 days, 62 How-to entries, 0 errors, 0 warnings). `test_v39` passes (44/44). Live style audit passes with only the two known items shared with weeks 8 to 10 (the anchor name "Half Kneeling Single Arm Cable Pulldown" over 36 chars, and the Assault Runner km/h line allowed since pc-v82).
