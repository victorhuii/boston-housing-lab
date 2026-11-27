"""Historical teaching prediction; only trusted locally trained model files load."""
import json,pickle
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
FEATURES=['CRIM','ZN','INDUS','CHAS','NOX','RM','AGE','DIS','RAD','TAX','PTRATIO']
EXCLUDED=['B','LSTAT']

def schema():
 report=json.loads((ROOT/'docs/evaluation.json').read_text())
 return dict(title='Boston Housing Lab',description='Compare a baseline, decision tree and random forest on historical data.',notice='Teaching only. Historical, biased and top-coded data; excluding B and LSTAT does not remove bias. Values are not modern house prices.',fields=[dict(name=f,label=f,type='number',step='any',default=report['training_ranges'][f]['median']) for f in FEATURES])

def validate_record(payload,ranges):
 if set(payload)!=set(FEATURES):raise ValueError('Provide exactly the documented eleven features; excluded variables are not accepted')
 values=[]
 for f in FEATURES:
  v=payload[f]
  if type(v) not in (int,float) or not np.isfinite(v):raise ValueError(f'{f} must be finite')
  if not ranges[f]['min']<=v<=ranges[f]['max']:raise ValueError(f'{f} is outside the training range')
  values.append(v)
 return pd.DataFrame([values],columns=FEATURES)

def action(payload):
 report=json.loads((ROOT/'docs/evaluation.json').read_text());frame=validate_record(payload,report['training_ranges']);path=ROOT/'runtime/model.pkl'
 if not path.is_file():raise ValueError('Train locally first: python train.py (see README). Model artifacts are intentionally not downloaded.')
 with path.open('rb') as f:model=pickle.load(f)
 return dict(historical_MEDV_thousands=float(model.predict(frame)[0]),selected_by='training-only cross-validation MAE',model=report['selected_model'],limitation='Historical teaching output; not a current valuation, causal estimate or prediction interval.')
