# Design choices

Boston Housing Lab — implementation rationale and tradeoffs.

| Choice | Why it fits this project | Cost or boundary |
| --- | --- | --- |
| Historical ethics-aware teaching scope | Explain the dataset retirement, engineered racial variable and target limitations. | Excluding B and LSTAT does not remove biased history or remaining proxies. |
| Training-fold preprocessing and family selection | Keep test outcomes out of imputation and parameter selection. | Random tract holdout does not establish geographic or temporal transportability. |
| Baseline tree and forest comparison | Make overfitting, leaf regularization and bagging measurable. | Historical MEDV units are not modern property valuations. |

## Evidence and scope

Single declared holdout and documented historical-data/proxy limitations. Retired, biased and top-coded historical dataset; teaching only, not a housing decision service.

Ownership: **Independent educational study**. Attribution and source notices remain in the [README](../README.md).

See [architecture](ARCHITECTURE.md) and [portfolio notes](PORTFOLIO.md) for implementation details and existing evidence. This documentation update does not add a new benchmark or training run.
