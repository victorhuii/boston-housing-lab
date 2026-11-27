import unittest
import numpy as np,pandas as pd
from sklearn.tree import DecisionTreeRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from lab import validate_record,FEATURES
from train import metrics
class Tests(unittest.TestCase):
 def test_input_exclusions_and_ranges(self):
  ranges={f:dict(min=0,max=10) for f in FEATURES};row={f:1 for f in FEATURES};self.assertEqual(list(validate_record(row,ranges).columns),FEATURES)
  for bad in ({**row,'B':1},{**row,'RM':float('nan')},{**row,'RM':11},{**row,'RM':True}):
   with self.assertRaises(ValueError):validate_record(bad,ranges)
 def test_imputation_is_fitted_on_training_only(self):
  x=pd.DataFrame({'a':[1.,3.,np.nan],'b':[2.,4.,6.]});p=Pipeline([('impute',SimpleImputer()),('model',DecisionTreeRegressor(random_state=42))]);p.fit(x,[1,2,3]);before=p.named_steps['impute'].statistics_.copy();p.predict(pd.DataFrame({'a':[100000.,np.nan],'b':[100000.,100000.]}));np.testing.assert_equal(before,p.named_steps['impute'].statistics_);self.assertEqual(before[0],2)
 def test_metrics_hand_reference(self):
  m=metrics([1,2,3],[1,2,5]);self.assertAlmostEqual(m['MAE'],2/3);self.assertAlmostEqual(m['RMSE'],np.sqrt(4/3));self.assertEqual(m['R2'],-1)
