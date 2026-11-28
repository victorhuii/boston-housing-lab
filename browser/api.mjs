import {predict} from './core.mjs';
let model;
async function json(path){const r=await fetch(path);if(!r.ok)throw Error('Could not load '+path);return r.json();}
export async function initialize(){
 const [m,report]=await Promise.all([json('model.json'),json('docs/evaluation.json')]);model=m;
 return {title:'Boston Housing Lab',description:'Try the trained random forest on historical housing features.',notice:'Historical teaching only. The dataset is biased and top-coded. B and LSTAT are excluded; this does not remove bias. These are not modern house prices.',source:'https://github.com/victorhuii/boston-housing-lab',architecture:'https://github.com/victorhuii/boston-housing-lab/blob/main/docs/ARCHITECTURE.md',evidence:'https://github.com/victorhuii/boston-housing-lab/blob/main/docs/RESULTS.md',report,fields:model.features.map(f=>({name:f,label:f,type:'number',step:'any',default:model.ranges[f].median,min:model.ranges[f].min,max:model.ranges[f].max}))};
}
export async function run(payload){if(!model)throw Error('Model is not ready.');return predict(payload,model);}
