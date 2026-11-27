# Recorded results

- median: CV MAE 6.696; test MAE 5.959, RMSE 8.564, R² -0.000.
- tree: CV MAE 3.320; test MAE 2.641, RMSE 4.004, R² 0.781.
- forest: CV MAE 2.845; test MAE 2.211, RMSE 3.757, R² 0.807.

Selected for the local app using training-only CV: **forest**. 404 training rows and 102 untouched test rows; seed 42. MAE/RMSE units are historical thousands of dollars.

## Method and limits

Decision trees, depth/leaf regularization, random-forest bagging, overfitting, five-fold cross-validation and regression metrics. Median imputation is fitted inside every CV fold. All family grids are declared in PROJECT_SCOPE.md; the app model is selected by CV MAE before the one test evaluation. Training/CV depth curves reuse the declared search results, adding no new test-set search.

The Boston dataset was retired from scikit-learn because of ethical problems. This project explicitly studies those limits as well as model behavior. B (an engineered racial variable) and LSTAT are excluded; this does not remove discriminatory history, other proxies or biased outcomes. MEDV is top-coded and spatially correlated; random holdout results do not establish modern, geographic or temporal validity. This is a historical teaching tool, never a current housing valuation service.

Full parameters, data identities and metrics are in [evaluation.json](evaluation.json).
