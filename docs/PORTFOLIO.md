# Boston Housing Lab

Repository: https://github.com/victorhuii/boston-housing-lab

## Website description

An ethics-aware historical regression lab comparing a median baseline, decision tree and random forest with train-only model selection.

![Measured results](assets/evaluation.png)

[SVG image](assets/evaluation.svg)

## Implementation contribution

Independent implementation inspired by Sajal Sharma’s portfolio. Decision trees, depth/leaf regularization, random-forest bagging, overfitting, five-fold cross-validation and regression metrics. Median imputation is fitted inside every CV fold. All family grids are declared in PROJECT_SCOPE.md; the app model is selected by CV MAE before the one test evaluation. Training/CV depth curves reuse the declared search results, adding no new test-set search.

## Measured evidence

- median: CV MAE 6.696; test MAE 5.959, RMSE 8.564, R² -0.000.
- tree: CV MAE 3.320; test MAE 2.641, RMSE 4.004, R² 0.781.
- forest: CV MAE 2.845; test MAE 2.211, RMSE 3.757, R² 0.807.

Selected for the local app using training-only CV: **forest**. 404 training rows and 102 untouched test rows; seed 42. MAE/RMSE units are historical thousands of dollars.

## Resume bullets

- Compared baseline, decision-tree and random-forest regressors on 506 historical observations using five-fold training-only cross-validation and a 102-row holdout.
- Built an educational inference app and documented proxy-feature exclusions, target censoring and historical validity limits; recorded forest test MAE of 2.211 in original historical $1,000 units.

## Limits and attribution

The Boston dataset was retired from scikit-learn because of ethical problems. This project explicitly studies those limits as well as model behavior. B (an engineered racial variable) and LSTAT are excluded; this does not remove discriminatory history, other proxies or biased outcomes. MEDV is top-coded and spatially correlated; random holdout results do not establish modern, geographic or temporal validity. This is a historical teaching tool, never a current housing valuation service.

Inspired by [the upstream Boston notebook](https://github.com/sajal2692/data-science-portfolio/blob/main/boston_housing/boston_housing.ipynb), MIT, Sajal Sharma. Original Boston data is cached from the documented scikit-learn 1.1.3 historical mirror, not redistributed. [Dataset ethics/removal documentation](https://scikit-learn.org/1.1/modules/generated/sklearn.datasets.load_boston.html). Unlike the upstream modified three-feature/scaled dataset, this study uses original MEDV units and 11 retained features; scores are not directly comparable.

## Hosted application

[Try the live browser app](https://boston-housing-lab.pages.dev). Added an independent JavaScript inference implementation of the frozen 100-tree forest, with float32-compatible thresholds and 400 exact Python-parity cases. Visitors can enter new feature values without an inference backend or Python installation. The historical holdout metrics are unchanged; port parity is not a new accuracy evaluation.
