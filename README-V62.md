# Hourglass V62 — Beginner Arms & Treadmill

This is an incremental update to V61. Upload the files inside `hourglass/` to the existing hosted repository; back up progress before updating. The original APK still loads the hosted site and is unchanged. The app's service-worker cache and version marker are updated to 62.

## Changes
- Independent upper-body baseline, defaulting to Very beginner. This reduces initial arm/back/chest sets and repetition targets without changing glute volume. Standard mode can be chosen later.
- Single 10 lb and 15 lb dumbbells added to setup guidance. These are options, not minimum weights. Start curls and rows with a light band or 2–5 lb household load if needed, lateral raises with empty hands or 1–3 lb bottles, and push-ups against a wall. The next resistance increment should be manageable; 10 to 15 lb is a 50% increase, not a mandatory step.
- Exercise-specific history continues to drive progression. Added light band triceps pressdowns (or close-grip wall push-ups if no safe anchor exists). Existing locked workout indices, sets and records are preserved; new workouts use the new plan.
- Optional treadmill walking in Today > Adaptive training > Equipment & optional treadmill. Easy 3–5 minute warm-up or optional 10–20 minute recovery walk, at conversational pace. Log actual minutes and undo the most recent entry today. Walking does not count toward glute sets, workout completion or rewards.
- Retains V61 glute training, seasonal journey, rewards, husband mode and backup state. No new external dependencies.

## Verification
See TEST-RESULTS.txt. Local Chromium tests cover the V61 regression suite, independent beginner upper-body settings, equipment guidance, treadmill log and undo, and locked-plan compatibility. The physical phone and hosted deployment have not been tested. Treadmill log is a manual entry, not a treadmill connection or automatic step counter. Actual safe starting loads must be chosen based on controlled performance, not assumed from the available dumbbells.
