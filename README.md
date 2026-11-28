# Boston Housing Lab

<!-- project-navigation:start -->
[Architecture](docs/ARCHITECTURE.md) · [Design choices](docs/DECISIONS.md) · [Portfolio](docs/PORTFOLIO.md) · [Demo and deployment](docs/DEPLOYMENT.md) · [Open app](https://boston-housing-lab.pages.dev)
<!-- project-navigation:end -->

An ethics-aware historical regression lab comparing a median baseline, decision tree and random forest with train-only model selection.

## Use online

[Open the working browser app](https://boston-housing-lab.pages.dev). Change any of the eleven feature inputs and run the frozen forest locally on your device. No account, Python installation or backend is required. The historical teaching limitations remain the same.

## Run locally

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python server.py --port 8781
```

Open http://127.0.0.1:8781. Setup/training commands below are explicit; the server never trains or downloads on startup. Model artifacts are trusted local files only, never downloaded pickles.

## Fetch and train once

```sh
python fetch.py
python train.py
```

The local evaluation ledger prevents accidental repeat test evaluations. Preserve it when reproducing; use a separate checkout and disclose repeated experiments.

## Learning concepts

Decision trees, depth/leaf regularization, random-forest bagging, overfitting, five-fold cross-validation and regression metrics. Median imputation is fitted inside every CV fold. All family grids are declared in PROJECT_SCOPE.md; the app model is selected by CV MAE before the one test evaluation. Training/CV depth curves reuse the declared search results, adding no new test-set search.

## Recorded results

- median: CV MAE 6.696; test MAE 5.959, RMSE 8.564, R² -0.000.
- tree: CV MAE 3.320; test MAE 2.641, RMSE 4.004, R² 0.781.
- forest: CV MAE 2.845; test MAE 2.211, RMSE 3.757, R² 0.807.

Selected for the local app using training-only CV: **forest**. 404 training rows and 102 untouched test rows; seed 42. MAE/RMSE units are historical thousands of dollars.

![Recorded evaluation figure](docs/assets/evaluation.png)

## Data and attribution

Inspired by [the upstream Boston notebook](https://github.com/sajal2692/data-science-portfolio/blob/main/boston_housing/boston_housing.ipynb), MIT, Sajal Sharma. Original Boston data is cached from the documented scikit-learn 1.1.3 historical mirror, not redistributed. [Dataset ethics/removal documentation](https://scikit-learn.org/1.1/modules/generated/sklearn.datasets.load_boston.html). Unlike the upstream modified three-feature/scaled dataset, this study uses original MEDV units and 11 retained features; scores are not directly comparable.

The Boston dataset was retired from scikit-learn because of ethical problems. This project explicitly studies those limits as well as model behavior. B (an engineered racial variable) and LSTAT are excluded; this does not remove discriminatory history, other proxies or biased outcomes. MEDV is top-coded and spatially correlated; random holdout results do not establish modern, geographic or temporal validity. This is a historical teaching tool, never a current housing valuation service.

See [full results](docs/RESULTS.md), [machine-readable evaluation](docs/evaluation.json), [portfolio copy](docs/PORTFOLIO.md), [scope](PROJECT_SCOPE.md), and [attribution](ATTRIBUTION.md).

## Checks

```sh
python -m unittest discover -s tests -v
node --check web/app.js
```

CI checks numerical/input behavior and real local HTTP routes. Raw data and local artifacts stay under ignored `runtime/`. The figure is generated from recorded evaluation, not a browser screenshot. Browser visual verification, when unavailable, is not claimed.

## Regenerate figures

```sh
python plot.py
```

Uses the recorded aggregate evaluation, without fetching data or retraining. Optional CNN example strips require the local training-produced fixture.
