# Hourglass V64 — Fuel & Breastfeeding Update

Based on V63. Workout engine, strength journal, treadmill, rewards, pairing and opt-in alerts remain unchanged. The APK is unchanged; deploy the web files as before.

## Nutrition changes
- Restores the original +450 kcal/day breastfeeding estimate (instead of V61–V63's +365). Editable under Fuel. This is a compatibility default, not a universal recommendation; the CDC generally recommends 330–400 additional kcal relative to pre-pregnancy intake, with individual variation.
- Restores the original 1,800 kcal app calculation floor in breastfeeding mode, not a clinical minimum or guarantee of sufficient energy/milk supply. No automatic breastfeeding deficit. Build adds 250 kcal to estimated maintenance.
- Existing saved breastfeeding calorie target is protected from downward automatic recalculations (including weight/activity changes). An explicit manual goal or confirmed recalculation can change it. Turning breastfeeding off clears that protection.
- Under Fuel > Customize calorie & protein goals, enter either or both goals and tap Save goals. Blank means automatic. Fixed manual goals survive reloads and check-ins. Recalculate automatic goals clears manual overrides and the protection after confirmation. Numerical input limits are interface safeguards, not clinical recommendations.
- The automatic protein target remains 0.8 g/lb (~1.76 g/kg), consistent with common resistance training guidance. Users can set the earlier 1 g/lb goal manually, if desired and compatible with their energy target. Protein, carbohydrate and fat estimates update together.
- Husband View shows the new targets and indicates custom goals only when nutrition/measurement sharing is enabled by the user; no new information is sent through ntfy.
- Corrected outdated breastfeeding, protein and rest-day nutrition education.

## Update
Back up progress in the app, then replace the hosted files with the contents of this folder. The version marker and service worker cache are updated to V64. Existing local storage key and backup schema are retained. No GitHub deployment or physical-phone testing was performed. Existing live Firebase/ntfy setup was not tested; companion test uses mocked delivery.

## Sources
- CDC: https://www.cdc.gov/breastfeeding-special-circumstances/hcp/diet-micronutrients/maternal-diet.html
- ISSN protein and exercise: https://pubmed.ncbi.nlm.nih.gov/28642676/
