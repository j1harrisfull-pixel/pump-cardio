# Programme – Week 10 (Mon 14 – Sun 20 Dec 2026) · live data (pc-v81) · v1 draft

`weeks/2026-12-14.json`, built by the Health & Fitness bot on Sun 13 Dec. Plan data only. Generator: gen_w10.py (not committed).
Status: waiting for James's approval before it goes to main (his rule from 4 Dec).

**Data.** No new History export since 23 Nov, so loads use double progression in the cues (all sets at the top of the
range → +2 kg, otherwise same weight and chase reps). The app's own weight suggestion still applies. Echo done Fri 4 Dec,
results pending: RPE 7 cap and all medical limits stay. Left shoulder: no update, so still no overhead pressing,
pullovers, halos or windmills; vertical pull stays the half kneeling single arm cable pulldown (band at home).

**New medication this week (not named in the app).** Possible light-headedness and nausea in the first weeks, so: no
burpee-type or fast floor-to-standing moves, "get up slowly" on every session with floor work, floor work grouped at the
end of Thursday, flows finish standing (`dir: up`), and a sip-water line in the safety text. The app's stop-signs line
already covers dizziness and feeling sick.

| Day | Session | Quality? | Key work | ≈ min |
|---|---|---|---|---|
| Mon 14 | Upper Strength · Bench + Pull | yes | A ×4: dumbbell bench 6–8 @31X1 (24 kg if 4 × 8 at 22 kg was clean, else stay and chase 8s) + half kneeling single arm cable pulldown 10 each side @3011. B ×4: chest supported row 10 @2112 (22 kg × 8–10 if 4 × 10 at 20 kg was clean) + dumbbell skull crusher 12. Every 2:00 × 4: close grip push up ×6 + push up ×6 + cable face pull ×12 | 46 |
| Tue 15 | Fartlek Run · 6 × 3:00 | yes (run) | 10 min easy, strides 4 × 0:20, fartlek 6 × 3:00 moderate / 1:30 easy, 8 min easy (≈ 8 km). Assault Runner surge 11.5–12 km/h | 50 |
| Wed 16 | Easy Run 5 km · Quiet Feet | – | running drills warm-up (A-march, ankle dribbles), 30 min easy | 35 |
| Thu 17 | Lower Strength · Squat + Hinge | moderate | 5-move morning flow. A ×4: goblet squat 6–8 @31X1 (22 kg if 4 × 10 at 20 kg was clean) + standing Pallof press 10 each side. B ×4: dumbbell RDL 6–8 @3111 (22 kg each hand if 4 × 10 at 20 kg was clean), leg swings between sets. Carry medley × 2: farmers 40 s, suitcase 30 s each side, 16 kg kettlebell front rack 30 s each side. C ×2: front foot elevated split squat 8 each side + single leg glute bridge 10 each side | 50 |
| Fri 18 | Recovery · Morning Flow | – | optional 5-move flow twice through, within 10 min of getting up | 10 |
| Sat 19 | Full Body Conditioning · Run + Bell Sandwich | yes | 5-move morning flow. 4 × (4:00 run steady + 3:00 bell round: kettlebell sumo deadlift ×10, kettlebell gorilla row ×6 each side, Russian swing ×12, 16 kg). 8 min easy run | 42 |
| Sun 20 | Long Run 8.5 km · Out and Back | – | 58 min easy (up from 55): out 29 min, home the same way | 64 |

Week 9 for comparison (app estimates): 44 / 49 / 35 / 50 / – / 42 / 61 min.

**New vs week 9.**
- Run quality rotates tempo (wk 9) → fartlek (wk 10), Nick Bare's tempo / fartlek / repeats rotation. Moderate time
  18 min (wk 9: 20 min), shorter reps with a float recovery so it feels different, not harder.
- Anchors unchanged (bench, pulldown, chest supported row, goblet squat, RDL) but tempo changes to 31X1 for bench and
  goblet squat, 2112 peak squeeze row, 3 s eccentric pulldown, RDL now straight sets with a mobility filler.
- New accessories: dumbbell skull crusher, standing Pallof press, front foot elevated split squat, single leg glute
  bridge. New kettlebell moves: sumo deadlift and gorilla row. New formats: push-up drop set (Every 2:00), carry
  medley (Dan John loaded carries), run + bell sandwich.
- Wednesday easy run gets a drills warm-up and a "quiet feet" hook instead of nose breathing.
- **Flagged for James to veto:** the 5-move morning flow (warm-up Thu and Sat, Friday recovery) and the calisthenics-style
  push-up drop set on Monday, both after Coach Blue (@coach.bluee), whom James liked on 8 Dec. Adapted: his "fold &
  reach" became hip hinge to tall reach (head never below the hips), his sofa stretch became a kneeling bench lat stretch
  (pain-free range for the left shoulder), arm swings stay below shoulder height. Nothing jumping, inverted or all-out.
  If James says no, Thu/Sat go back to the week 9 hip prep / kettlebell warm-ups and Monday back to a push + pull EMOM.

**Hard sessions:** Mon (volume + density), Tue (fartlek), Sat (run + bell). All capped at moderate, RPE 7.

## Week 11 plan
Keep the anchors for one more week (Filly holds priority lifts ~6 weeks; these started week 8) and progress from the
next export. Long run to 60 min. Run quality next: controlled repeats (e.g. 5 × 4:00 moderate) or hills. Revisit
the RPE cap after the echo result and overhead work after a shoulder update. Ask James for a History export.

**Checks (13 Dec).** `scripts/check-week.sh` passes (also with no other weeks loaded, so every How-to is in this file).
The standard style audit (tests/test_audit.py pointed at this week) is down to two known items it shares with weeks 8
and 9: the anchor name "Half Kneeling Single Arm Cable Pulldown" is over 36 characters, and the Assault Runner km/h line
(allowed since pc-v82, the audit's pace rule predates it).
