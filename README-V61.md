# Hourglass v61 — Adaptive Growth update

## Installation / preserving your progress
1. On the current app, open Progress → Settings & backup → Copy backup code. Store it somewhere private before replacing files. A backup contains personal training and body data.
2. Extract this ZIP. Replace the files in the existing Hourglass website/repository with the contents of the `hourglass` folder, keeping the same hosting URL. `index.html`, `husband.html`, `sw.js`, and `version.txt` must be updated together. No deployment has been performed.
3. Reopen the existing app after the new site is published. The original APK is included unchanged: inspection of its DEX shows it loads the existing `https://vyd02.github.io/Hourglass/` website; it is not a new standalone APK. Do not reinstall it just to update the workouts.
4. The browser's same-origin saved data should be retained. If moving to a different origin/device, restore the backup explicitly. Completed workouts, rewards, XP, measurements, settings, and lesson history are retained by the migration; old exercise-index counters are archived in `legacyTraining` within the backup so old sets cannot be misattributed to the new movements. An unfinished legacy workout starts afresh in the new plan; no old reps or loads are invented. Old completed sessions remain marked complete.
5. The HTML can also be opened directly for training on browsers that support local-file storage; storage behavior varies by browser. The original offline shell is retained with a new cache version. Hosted service-worker installation, real-device storage persistence, and Firebase pairing were not verified in this environment.

## Training engine
The prior automatic two-season lower-body boost is removed. Calendar seasons remain for lessons, motivation and themes; they no longer dictate resistance or automatically schedule deloads.

| Day | Exercise | Standard sets × reps | Rest |
|---|---|---|---|
| Mon A | Hip thrust | 3 × 8–12 | 150 s |
| Mon A | Romanian deadlift | 2 × 8–12 | 150 s |
| Mon A | Side-lying hip abduction | 2 × 15–25/leg | 75 s |
| Wed B | Incline push-up | 3 × 8–12 | 120 s |
| Wed B | Supported one-arm row | 3 × 8–12/arm | 120 s |
| Wed B | Lateral raise | 2 × 12–20 | 75 s |
| Wed B | Biceps curl | 2 × 10–15 | 75 s |
| Wed B | Dead bug | 2 × 6–10/side | 60 s |
| Thu C | Bulgarian split squat (or supported B-stance RDL in knee-friendly mode) | 2 × 8–12/leg | 150 s |
| Thu C | Hip thrust | 3 × 10–15 | 150 s |
| Thu C | Band hip abduction | 2 × 15–25/leg | 75 s |
| Sat D | Optional dead bug and side plank | 1 set each | 60 s |

Standard: 14 glute-related sets (10 hip extension, 4 abduction), not 14 identical gluteus maximus sets. Gentle: 10 (8 hip extension, 2 abduction). The existing warm-up and stretch options are retained; warm-ups are not hard sets. Unilateral sets are counted once after both sides. The previous program prescribed four lower-body-heavy sessions; many sets were redundant. New weekly plan advances after three core sessions are completed or marked for recovery. Optional Day D remains accessible and is not required. Level 20 now takes 150 completed sessions; existing XP/coins/awards are not revoked.

### Adaptive progression
Enter actual resistance (e.g. `30 lb total`, `light band`, or `bodyweight / counter push-up`), reps, estimated RIR, and controlled/broken form before logging a set. Use consistent labels; both sides are completed before recording unilateral reps (use the weaker side's reps). The coach uses the latest finished comparable exercise record. When all prescribed sets reach the prior top of the rep range with at least one rep left, good form, and consistent resistance, it recommends a small safe increase. At the equipment limit it can extend rep targets toward 25, then recommends a more challenging variation or additional resistance if needed. No automatic prescription of a specific weight. Poor form, failed reps or low reps prompt a conservative recommendation. Pain flags override progression advice. The adaptive rules are practical coaching heuristics, not a validated clinical algorithm. RIR is self-reported and may be inaccurate, especially for beginners.

### Recovery
Two readiness flags (sleep, soreness, fatigue, recent strength drop), a return after a gap of at least 14 days, or a repeated comparable performance decline trigger fewer sets and easier effort. Glute sessions are spaced by at least one full calendar day without hard glute training. Recovery days can replace a session without losing earned XP. The app does not diagnose pain or overtraining. Stop for sharp pain, worsening tenderness, or unexplained bruising and seek appropriate medical evaluation. A pain-stop button records the problem; future progression is conservative. Knee-friendly mode swaps the split squat for a supported B-stance RDL. Session exercise selections and set counts lock once logging starts.

### Progress, nutrition and privacy
The Strength Journal records actual sets with windows of 7 days, 4, 8, 12, 26 and 52 weeks, separates hip-extension and abduction work, and displays first and latest logged performance. Hard sets are defined operationally as controlled working sets recorded at 0–3 RIR; they are not a measurement of muscle growth. Body measurement sharing in husband mode is off by default; existing previously shared snapshots cannot be recalled from another device. Paired workout/strength summaries use the original existing network integration. No new API, subscription or dependency is required. Nutrition estimates now use a general protein target of 0.8 g/lb (~1.76 g/kg), and a 365 kcal lactation adjustment when the user enables breastfeeding mode. Existing goal settings are preserved rather than forced into a surplus. Energy requirements vary; do not intentionally restrict intake during breastfeeding without individual guidance.

## Research basis
- ACSM position stand, 2026. Resistance Training Prescription for Muscle Function, Hypertrophy, and Physical Performance in Healthy Adults. https://pubmed.ncbi.nlm.nih.gov/41843416/ — higher weekly volume (~10 or more sets per muscle group) can enhance hypertrophy; complex periodization or failure is not consistently required. Our 10–14 glute-related sets are a starting decision, not a universal optimum.
- Krause Neto et al., 2025. The impact of resistance training on gluteus maximus hypertrophy: a systematic review and meta-analysis. https://pubmed.ncbi.nlm.nih.gov/40276368/ — supports hip thrusts, squat variations and combinations of resisted hip extension movements. Does not establish a precise optimal home program for this individual.
- Singer et al., 2024. Give it a rest: a systematic review with Bayesian meta-analysis on the effect of inter-set rest interval duration on muscle hypertrophy. https://pubmed.ncbi.nlm.nih.gov/39205815/ — possible small benefit from rests exceeding 60 seconds; longer compound rests help preserve performance.
- CDC Maternal Diet and Breastfeeding. https://www.cdc.gov/breastfeeding-special-circumstances/hcp/diet-micronutrients/maternal-diet.html — additional energy intake is generally 330–400 kcal/day compared with pre-pregnancy intake, individualized by circumstances.

## Verification / limitations
`tests/check_app.py` exercises the actual HTML in Chromium at a mobile viewport, using document injection and a simulated localStorage seed because direct navigation was blocked. Verified: legacy migration, XP preservation, archived partial sets, all five sampled weeks across four seasons, gentle/standard volume, readiness flags, required per-set data, set undo, timer, progression, equipment-limit rep expansion, knee substitution, pain stop, recovery entry, 52-week progression simulation, reward levels, strength progress, husband snapshot privacy, and absence of uncaught page errors in that run. JavaScript syntax was checked separately. No Android device, deployment, remote Firebase sync or installed PWA offline-cache test was performed. Added training features are rule-based and do not guarantee glute growth. Optional photo storage, automated image measurement, and an optional third hard glute session are not included; the simpler two-day structure was prioritized. New movement demos that lack matching animation use instructions and optional video search instead of inaccurate animations. This update is not a redesign and some older educational content/reward wording may remain.
