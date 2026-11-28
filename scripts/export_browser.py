"""Export trusted locally trained forest weights, not the raw training table."""
import argparse,hashlib,json,pickle
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--checkpoint',type=Path,default=ROOT/'runtime/model.pkl');a=p.parse_args()
raw=a.checkpoint.read_bytes();pipeline=pickle.loads(raw);model=pipeline.named_steps['model'];report=json.loads((ROOT/'docs/evaluation.json').read_text())
assert model.__class__.__name__=='RandomForestRegressor' and model.n_features_in_==11
features=['CRIM','ZN','INDUS','CHAS','NOX','RM','AGE','DIS','RAD','TAX','PTRATIO']
trees=[]
for estimator in model.estimators_:
 t=estimator.tree_;trees.append(dict(feature=t.feature.tolist(),threshold=t.threshold.tolist(),left=t.children_left.tolist(),right=t.children_right.tolist(),value=t.value[:,0,0].tolist()))
public=dict(format=1,features=features,ranges=report['training_ranges'],trees=trees,source_sha256=hashlib.sha256(raw).hexdigest(),selected_model=report['selected_model'],export_note='Numeric fitted parameters from the frozen local model; no raw table or Python pickle.')
(ROOT/'browser/model.json').write_text(json.dumps(public,separators=(',',':'),allow_nan=False)+'\n')
rng=np.random.default_rng(90210);lo=np.array([report['training_ranges'][f]['min'] for f in features]);hi=np.array([report['training_ranges'][f]['max'] for f in features]);median=np.array([report['training_ranges'][f]['median'] for f in features])
x=np.vstack([median,lo,hi,rng.uniform(lo,hi,(256,11))])
# Exercise float32 tree-input and split-boundary behavior within the declared range.
for tree in trees[:5]:
 for feature,threshold in zip(tree['feature'][:12],tree['threshold'][:12]):
  if feature>=0 and lo[feature]<=threshold<=hi[feature]:
   for value in (threshold,float(np.nextafter(np.float32(threshold),np.float32(-np.inf))),float(np.nextafter(np.float32(threshold),np.float32(np.inf)))):
    if lo[feature]<=value<=hi[feature]:
     row=median.copy();row[feature]=value;x=np.vstack([x,row])
import pandas as pd
y=pipeline.predict(pd.DataFrame(x,columns=features))
(ROOT/'browser_tests/parity.json').write_text(json.dumps(dict(source_sha256=public['source_sha256'],cases=[dict(input=dict(zip(features,row.tolist())),expected=float(value)) for row,value in zip(x,y)]),separators=(',',':'))+'\n')
print('Exported',len(trees),'trees and',len(x),'Python parity cases without retraining')
