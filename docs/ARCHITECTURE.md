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
