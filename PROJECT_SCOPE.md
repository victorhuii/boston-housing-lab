# Boston Housing Lab

Historical ethics-aware regression exercise on the original 506-row Boston data. Exclude B and LSTAT from training; retaining other proxies does not remove historical bias. Target remains historical MEDV in thousands of dollars, top-coded at 50, never modern valuations. Seed 42 outer 80/20 split. Compare median dummy, decision tree (depth 2/4/8/None, min leaf 1/5), random forest (100 trees, depth 4/None, min leaf 1/3). Five-fold shuffled training-only CV selects by MAE. Fit imputation inside each fold. Publish train/CV/test MAE, RMSE, R² for all predeclared families; select the app model only by CV, evaluate the test once. Include a teaching depth curve using training/CV data only. App predicts historical educational outcomes with out-of-training-range checks, no real-estate advice.

## Acceptance

- Independent runnable local app, bounded inputs and explicit errors.
- Frozen evaluation choices, meaningful checks and recorded results.
- Source provenance, attribution, honest limits and portfolio Markdown/figures.
- Minimal off-white/navy/teal UI; no paid APIs or live services required after setup.
- Lightweight CI, separate Desktop/GitHub repo, lowercase milestone commits.
