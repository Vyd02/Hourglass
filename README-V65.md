# Hourglass V65 — Glute Progression

V65 builds on V64 without changing the storage schema version or deleting recorded workouts. Back up from Progress before replacing the hosted files. The Android APK remains unchanged and loads the hosted site. Replace the site files, including version.txt, sw.js and husband.html together.

## Changes
- After each logged glute set, the coach uses actual reps, reported reps in reserve (RIR), form and equipment limits to recommend the next set. Recovery sessions and poor form/pain do not trigger load increases.
- Before recording the first set, open Glute exercise difficulty to choose floor bridge, B-stance or single-leg hip thrust, B-stance RDL, or supported split squat where applicable. Choices are per session and logged under distinct exercise IDs. Existing locked sessions keep their original movements. Knee-friendly substitution remains active.
- Strength journal and opt-in Husband View now provide recent effort-quality guidance. Challenging sets are controlled sets with 0–3 reported RIR, excluding recovery sessions in the new quality report. This is a training proxy, not a measurement of muscle growth. The app advises improving effort before adding volume.
- Preserves V64 breastfeeding calorie protection and custom goals, beginner arms, treadmill, rewards and opt-in workout alerts.

## Scope and limitations
The original 10/14 planned-set levels remain. Automatic 16–18-set escalation, a third glute day, formal per-muscle assessment, new plateau detection and an automatic variation-switching engine are not included. Variations are chosen by the user, not silently changed. Progress is based on logged reps/effort; actual results depend on equipment, technique, nutrition and recovery. No required purchase. Existing V61 research references remain in README-V61.md. The new logic uses conservative coaching heuristics, not a validated individualized hypertrophy prediction.

## Testing
All four local Chromium test scripts passed (see TEST-RESULTS.txt). Tests use simulated data and mocked network; physical phones, live Firebase/ntfy and hosted deployment were not tested.
