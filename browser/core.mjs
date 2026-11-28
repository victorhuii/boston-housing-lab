export function predict(payload,model){
 const features=model.features;
 if(!payload||typeof payload!=='object'||Array.isArray(payload)||Object.keys(payload).length!==features.length||Object.keys(payload).some(k=>!features.includes(k)))throw Error('Provide exactly the eleven documented features.');
 const x=features.map(f=>{const v=payload[f],r=model.ranges[f];if(typeof v!=='number'||!Number.isFinite(v))throw Error(f+' must be finite.');if(v<r.min||v>r.max)throw Error(f+' is outside the training range.');return Math.fround(v);});
 let sum=0;
 for(const tree of model.trees){let i=0,steps=0;while(tree.left[i]!==-1){if(++steps>tree.feature.length)throw Error('Invalid model tree.');i=x[tree.feature[i]]<=tree.threshold[i]?tree.left[i]:tree.right[i];}sum+=tree.value[i];}
 return {historical_MEDV_thousands:sum/model.trees.length,selected_by:'training-only cross-validation MAE',model:model.selected_model,limitation:'Historical teaching output; not a current valuation, causal estimate or prediction interval.'};
}
