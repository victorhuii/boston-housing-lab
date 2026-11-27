"""Regenerate figures from recorded evidence without retraining."""
from pathlib import Path
import json
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/portfolio-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.prop_cycle':plt.cycler(color=['#0F766E','#111827','#0F766E99']),'figure.facecolor':'#F8FAFC','axes.facecolor':'#F8FAFC','font.size':11})
def save(root,fig):
 for ext in ('png','svg'):fig.savefig(root/f'docs/assets/evaluation.{ext}',dpi=150,bbox_inches='tight')

root=Path(__file__).resolve().parent;r=json.loads((root/'docs/evaluation.json').read_text());fig,axes=plt.subplots(1,2,figsize=(11,4.2),layout='constrained');curves=[x for x in r['depth_curve'] if x['leaf']==1];labels=[str(x['depth']) if x['depth'] else 'unlimited' for x in curves]
for k,label in [('train_MAE','Training'),('cv_MAE','Cross-validation')]:axes[0].plot(labels,[x[k] for x in curves],marker='o',label=label)
axes[0].set(title='Decision-tree depth and overfitting',ylabel='Historical MEDV MAE ($1,000 units)',xlabel='Maximum depth');axes[0].legend(frameon=False);axes[1].bar([x['model'] for x in r['models']],[x['test']['MAE'] for x in r['models']],color=['#111827','#0F766E99','#0F766E']);axes[1].set(title='Single held-out evaluation',ylabel='MAE ($1,000 historical units)');save(root,fig)
