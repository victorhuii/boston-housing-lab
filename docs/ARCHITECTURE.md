# Architecture

Historical regression comparing a baseline, decision tree, and random forest with training-only cross-validation.

## Data flow

```mermaid
flowchart TD
    n0["Cached historical Boston table"]
    n1["B and LSTAT exclusions"]
    n2["Outer holdout and training-only imputation CV"]
    n3["CV-selected regression family"]
    n4["Single declared test and local teaching app"]
    n0 --> n1
    n1 --> n2
    n2 --> n3
    n3 --> n4
```

## Source map

- [fetch.py](../fetch.py)
- [train.py](../train.py)
- [lab.py](../lab.py)
- [server.py](../server.py)
- [web/app.js](../web/app.js)

## Evidence and boundaries

Single declared holdout and documented historical-data/proxy limitations. Retired, biased and top-coded historical dataset; teaching only, not a housing decision service.

See [setup and recorded results](../README.md), [design choices](DECISIONS.md), and [portfolio notes](PORTFOLIO.md).

## Hosted browser application

`browser/api.mjs` loads the numeric forest and existing evaluation metadata. `browser/core.mjs` validates the eleven features, converts inputs to float32 like scikit-learn, traverses each frozen tree and averages its leaf outputs. `browser/app.mjs` handles the form and renders the result without an API call.

The public `browser/model.json` contains derived fitted parameters and training-range aggregates, not the raw table or an executable pickle. The trusted Python pipeline remains local. `scripts/export_browser.py` creates the numeric export and independent Python-reference fixtures; the Pages build only packages the checked-in assets.

The original historical evaluation has not been rerun or retuned. Four hundred generated/boundary-case port checks match the Python predictions exactly; these are implementation-parity checks, not new model-quality measurements.
