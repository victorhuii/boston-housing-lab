# Working browser application

Replace the recorded-only site with the same frozen random-forest prediction used locally. No retraining, dataset substitution, paid service or Python installation for visitors.

Acceptance:

- All eleven bounded inputs work; excluded variables and nonfinite values are rejected.
- The published numeric forest evaluates locally on the device; no pickle or raw dataset is served.
- Predictions match the trusted Python pipeline on independently generated normal/boundary inputs.
- The historical-dataset limitations and unchanged recorded evaluation remain visible.
- Build, browser-core checks, local HTTP regressions, Cloudflare publication and deployed-asset verification pass. Actual browser/device QA is reported separately.
