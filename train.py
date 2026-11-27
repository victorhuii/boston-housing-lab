import argparse,hashlib,json,pickle,platform
from pathlib import Path
from datetime import datetime,timezone
import numpy as np,pandas as pd,sklearn
from sklearn.dummy import DummyRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split,KFold,GridSearchCV
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
from lab import ROOT,FEATURES,EXCLUDED

def read_data(path):
 df=pd.read_csv(path,skiprows=1)
 if list(df.columns)!=FEATURES[:11]+['B','LSTAT','MEDV'] or df.shape!=(506,14):raise ValueError('Unexpected original Boston schema/shape')
 if not np.isfinite(df.to_numpy(float)).all() or not df.MEDV.between(0,50).all():raise ValueError('Invalid historical values')
 return df[FEATURES],df.MEDV

def estimator(model):return Pipeline([('impute',SimpleImputer(strategy='median')),('model',model)])
def metrics(y,p):return dict(MAE=float(mean_absolute_error(y,p)),RMSE=float(np.sqrt(mean_squared_error(y,p))),R2=float(r2_score(y,p)))
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--data',type=Path,default=ROOT/'runtime/boston.csv');a=parser.parse_args();ledger=ROOT/'runtime/evaluation-ledger.json'
 if ledger.exists():raise SystemExit('Recorded evaluation already exists. Preserve it; use a separate checkout for a disclosed replication.')
 x,y=read_data(a.data);train,test=train_test_split(np.arange(len(x)),test_size=.2,random_state=42);cv=KFold(5,shuffle=True,random_state=42)
 candidates=[('median',DummyRegressor(strategy='median'),{}),('tree',DecisionTreeRegressor(random_state=42),{'model__max_depth':[2,4,8,None],'model__min_samples_leaf':[1,5]}),('forest',RandomForestRegressor(n_estimators=100,random_state=42,n_jobs=1),{'model__max_depth':[4,None],'model__min_samples_leaf':[1,3]})]
 searches={};rows=[]
 for name,model,grid in candidates:
  search=GridSearchCV(estimator(model),grid,scoring='neg_mean_absolute_error',cv=cv,return_train_score=True,n_jobs=1);search.fit(x.iloc[train],y.iloc[train]);searches[name]=search
  rows.append(dict(model=name,parameters=search.best_params_,cv_MAE=float(-search.best_score_),cv_MAE_std=float(search.cv_results_['std_test_score'][search.best_index_]),train=metrics(y.iloc[train],search.predict(x.iloc[train]))))
 selected=min(rows,key=lambda r:r['cv_MAE'])['model']
 # The family and parameters are frozen before the single test evaluation pass.
 ledger.write_text(json.dumps(dict(selected=selected,train_rows=train.tolist(),test_rows=test.tolist(),created=datetime.now(timezone.utc).isoformat()),indent=2))
 for row in rows:row['test']=metrics(y.iloc[test],searches[row['model']].predict(x.iloc[test]))
 with (ROOT/'runtime/model.pkl').open('wb') as f:pickle.dump(searches[selected].best_estimator_,f)
 tree=searches['tree'];curve=[dict(depth=p['model__max_depth'],leaf=p['model__min_samples_leaf'],train_MAE=float(-tree.cv_results_['mean_train_score'][i]),cv_MAE=float(-tree.cv_results_['mean_test_score'][i])) for i,p in enumerate(tree.cv_results_['params'])]
 report=dict(summary=f'506 historical observations; 404 training / 102 held-out rows. Model selected by five-fold training CV: {selected}.',table=[['Model','Train MAE','CV MAE','Test MAE']]+[[r['model'],round(r['train']['MAE'],3),round(r['cv_MAE'],3),round(r['test']['MAE'],3)] for r in rows],figure='/docs/assets/evaluation.png',figure_alt='Training versus cross-validation error and held-out model errors',source=json.loads((ROOT/'runtime/source.json').read_text()),environment=dict(python=platform.python_version(),sklearn=sklearn.__version__,numpy=np.__version__),seed=42,excluded=EXCLUDED,features=FEATURES,selected_model=selected,models=rows,depth_curve=curve,training_ranges={f:dict(min=float(x.iloc[train][f].min()),max=float(x.iloc[train][f].max()),median=float(x.iloc[train][f].median())) for f in FEATURES},split=dict(training=404,test=102,train_indices_sha256=hashlib.sha256(train.tobytes()).hexdigest(),test_indices_sha256=hashlib.sha256(test.tobytes()).hexdigest()),limitations=['Original historical Boston dataset, not the upstream notebook’s modified three-feature/scaled dataset; scores are not directly comparable.','B and LSTAT excluded; remaining geographical/socioeconomic proxies and biased historical targets remain.','Random tract holdout does not establish temporal or geographic transportability.','MEDV is in historical thousands of dollars and is top-coded at 50.','The test split is evaluated once for each predeclared family, with no test-based tuning or winner selection.'])
 (ROOT/'docs/evaluation.json').write_text(json.dumps(report,indent=2)+'\n');print(report['table'])
if __name__=='__main__':main()
