"""Static, client-side replication of the two frozen Hengzhou study models."""
import json
from pathlib import Path

import streamlit as st
from streamlit.components.v1 import html

st.set_page_config(page_title="Cirrhosis documentation | Hengzhou study", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown("""<style>
[data-testid="stMainBlockContainer"] {max-width:1150px; padding:3.5rem 1.25rem 0}
@media(max-width:680px) {[data-testid="stMainBlockContainer"] {padding:3.4rem .5rem 0}}
</style>""", unsafe_allow_html=True)
params = json.loads(Path(__file__).with_name("parameters.json").read_text(encoding="utf-8"))
page = r"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hengzhou study calculator</title>
<style>
*{box-sizing:border-box}
:root{--ink:#173347;--teal:#006f72;--sub:#456173;--blue:#485f91;--line:#c7dadd}
body{margin:0;color:var(--ink);font:16px/1.38 Arial,sans-serif;font-variant-numeric:tabular-nums;background:white}
main{max-width:1090px;margin:auto;padding:10px 7px}
header,.row,.level,.scale{display:flex;align-items:center;justify-content:space-between;gap:10px}
header{gap:17px;border-bottom:2px solid var(--ink);padding:2px 0 15px}
.intro{flex:1}
.kicker{color:var(--teal);text-transform:uppercase;font-size:13px;letter-spacing:1.8px;font-weight:700}
h1{margin:4px 0 1px;font-size:clamp(24px,3vw,34px);line-height:1.15;letter-spacing:-.8px}
p{margin:6px 0 0;color:var(--sub)}
.scope{font-size:15px}
.guard{font-size:14px;font-weight:bold;color:var(--teal);line-height:1.5;border-left:2px solid var(--line);padding-left:18px}
.grid{display:grid;grid-template-columns:minmax(0,1.29fr) minmax(0,1fr);gap:28px;margin:21px 0 16px}
.fields{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:13px 16px}
h2{font-size:21px;letter-spacing:-.45px;margin:0}
.row{margin-bottom:17px}
label{font-size:15px;font-weight:bold;display:block}
.unit{font-weight:normal;font-size:13px;color:var(--sub);white-space:nowrap}
input,select,button{font:inherit;min-width:0;background:white;color:var(--ink)}
input,select{font-size:18px;display:block;width:100%;border-radius:5px;border:1px solid #a3bbc3;padding:6px 10px;margin-top:4px;height:39px}
button{cursor:pointer;border-radius:5px;padding:7px 11px;font-weight:bold;font-size:14px;line-height:1.2;border:1px solid #afc7ca;color:var(--teal)}
button:hover{background:#e9f6f5}
input:focus,select:focus,button:focus-visible{outline:3px solid #38a5a763;outline-offset:1px;border-color:var(--teal)}
input[aria-invalid=true]{border-color:#b95e34;background:#fff7f2}
.reset{align-self:end;height:39px;background:#eef7f7;border-color:#c5dfdf}
.result{padding:20px 24px;background:#f0f7f7;border-radius:9px;display:flex;flex-direction:column;justify-content:space-between;gap:13px}
#mode{color:var(--teal);font-weight:bold;font-size:14px}
.description{font-size:15px;margin-bottom:2px}
.level{align-items:baseline;font-weight:bold;font-size:17px}
output{font-size:32px;color:var(--teal);font-weight:700;letter-spacing:-.7px}
.track{height:12px;width:100%;border-radius:3px;background:#d7e6e7;margin:4px 0 6px;overflow:hidden}
.bar{background:var(--teal);height:100%}
.blue .bar{background:var(--blue)}.blue output{color:var(--blue)}
.scale{color:var(--sub);font-size:13px}
.index{border-top:1px solid var(--line);padding-top:10px}.index output{font-size:26px;color:var(--ink)}
.small,.notice{color:var(--sub);font-size:14px}
.notice{margin-top:12px}
#status{font-size:14px;margin:0}
#status.error{color:#963507;font-weight:bold}
aside{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:13px 0;font-size:15px}
aside strong{color:var(--teal)}
details{padding:12px 0;border-bottom:1px solid var(--line);font-size:15px}
summary{cursor:pointer;font-size:16px;font-weight:bold}
@media(max-width:1000px){.grid{gap:18px}.fields{gap:12px}.result{padding:16px}label{font-size:14px}.unit{font-size:12px}.level{font-size:16px}.guard{font-size:13px}output{font-size:27px}}
@media(max-width:880px){.grid{grid-template-columns:1fr}.result{gap:15px}.guard{display:none}.fields{gap:12px 15px}.row{margin-bottom:12px}}
@media(max-width:530px){.fields{grid-template-columns:repeat(2,minmax(0,1fr))}.reset{grid-column:1/-1}main{padding:6px 5px}header svg{display:none}.row{flex-wrap:wrap}h2{font-size:19px}h1{font-size:25px}.result{padding:15px}.level{font-size:15px}.unit{font-size:12px}}
</style></head>
<body><main>
<header>
<svg width="61" height="58" viewBox="0 0 64 60" aria-hidden="true" fill="none" stroke="#006f72" stroke-width="2.7" stroke-linejoin="round" stroke-linecap="round">
<path d="M5 34C4 19 14 9 27 9c8 0 12 5 19 6l11 1c5 1 5 6-1 10l-13 7c-4 3-10 2-15 5l-12 9C8 53 5 45 5 34Z" fill="#e6f4f4"/>
<path d="M36 14c-3 10 4 12-5 22M20 45l7 2 4-6"/>
<circle cx="45" cy="39" r="10" fill="white" stroke="#173347"/><path d="m52 46 8 8M40 39h10M45 34v10" stroke="#173347"/>
</svg>
<div class="intro"><div class="kicker">Hengzhou &nbsp; / &nbsp; Research calculator</div>
<h1>Cirrhosis documentation at discharge</h1>
<p class="scope">Admission blood tests in a cohort selected from steatosis and cirrhosis discharge lists</p></div>
<div class="guard">Synthetic inputs only<br>No clinical use</div>
</header>
<div class="grid">
<section>
<div class="row"><h2>Admission profile</h2><button type="button" id="partial">Try missing values</button></div>
<div class="fields" id="fields"></div>
<p class="notice">* Required. Laboratory units are assumed. Leave optional tests blank to use the development medians.</p>
</section>
<section class="result" aria-live="polite">
<div><div class="level"><h2>Model comparison</h2><span id="mode">Synthetic example</span></div>
<p class="description">Estimated probability of a cirrhosis term in the discharge diagnosis within the study sample.</p></div>
<div><div class="level">Neural network <output id="MLP"></output></div><div class="track"><div class="bar" id="MLPbar"></div></div><div class="scale"><span>0%</span><span>50%</span><span>100%</span></div></div>
<div class="blue"><div class="level">Logistic regression <output id="LR"></output></div><div class="track"><div class="bar" id="LRbar"></div></div><div class="scale"><span>0%</span><span>50%</span><span>100%</span></div></div>
<div class="index"><div class="level">FIB-4 index <output id="fib"></output></div>
<div class="small">A separate numerical index without a probability scale.</div></div>
<p role="status" id="status"></p>
</section></div>
<aside><strong>Research use only.</strong> Use fictional values only. Never enter real patient data. These scores describe discharge documentation in a selected hospital sample. They cannot establish disease status, progression or the need for treatment.</aside>
<details><summary>Study population and interpretation</summary>
<p>The study included adults from two diagnosis-selected lists at one hospital. No cirrhosis term appeared in the available prior diagnoses or the admission diagnosis. Most patients had no earlier stay available in these lists. Patients with specified alert terms or insufficient core data were excluded.</p>
<p>The models used 5,441 patients discharged in 2023 and 2024 for development. Temporal validation included 2,162 different patients discharged in 2025. The study endpoint was a discharge mention of cirrhosis during the same stay. Independent disease ascertainment and recognition at admission were unavailable.</p>
<p>The two estimates use the same 14 inputs. The study compared ranked lists at equal review capacity. A single example cannot reproduce a cohort ranking or indicate whether a record belongs in a review queue. Performance in consecutive admissions or other hospitals is unknown.</p>
</details>
<details><summary>Calculation, units and privacy</summary>
<p>Both models log-transform positive test values, substitute logged training medians for missing optional tests, and apply fixed development centering and scaling. The neural network has 32 rectified linear units. Each model applies its own logistic calibration. Bars show the calibrated scores on a common 0% to 100% scale.</p>
<p>FIB-4 equals age multiplied by AST and divided by the product of platelet count and the square root of ALT. The assumed laboratory units require confirmation against the original reports. Numerical limits are software safeguards only.</p>
<p>All calculations run inside your browser. This component has no upload, storage or transmission of entered values. The hosting service may process ordinary connection metadata.</p>
</details>
</main>
<script>
"use strict";
const spec=__MODEL__;
function sigmoid(z){
  const a=Math.exp(-Math.abs(z));
  return z>=0?1/(1+a):a/(1+a);
}
function predict(values,name){
  const model=spec.models[name], prep=model.preprocess;
  let x=values.map((v,i)=>{
    const raw=i<2?v:(v===null?prep.median[i]:Math.log(v));
    return (raw-prep.center[i])/prep.scale[i];
  });
  model.weights.forEach((matrix,i)=>{
    const logits=model.bias[i].map((b,j)=>b+matrix.reduce((s,row,k)=>s+x[k]*row[j],0));
    x=logits.map(z=>model.activation[i]==="relu"?Math.max(0,z):sigmoid(z));
  });
  const p=Math.min(1-spec.clip,Math.max(spec.clip,x[0]));
  return sigmoid(model.calibration.intercept+model.calibration.slope*Math.log(p/(1-p)));
}
function fib4(values){return values[0]*values[3]/(values[2]*Math.sqrt(values[4]));}
const fields=[
  ["Age","years"],["Recorded sex",""],["Platelets","10⁹/L"],
  ["AST","U/L"],["ALT","U/L"],["Albumin","g/L"],
  ["INR",""],["Total bilirubin","µmol/L"],["GGT","U/L"],
  ["ALP","U/L"],["Globulin","g/L"],["WBC","10⁹/L"],
  ["Hemoglobin","g/L"],["Creatinine","µmol/L"]
];
const full=[58,1,130,45,42,38,1.12,21,73,91,32,6,132,80];
const partial=[69,0,138,66,53,null,1.13,23,null,null,35,6,125,72];
const el=id=>document.getElementById(id);
const nodes=fields.map(([name,unit],i)=>{
  const label=document.createElement("label");
  label.innerHTML=name+(i<5?"*":"")+' <span class="unit">'+unit+'</span>';
  const input=document.createElement(i===1?"select":"input");
  if(i===1){
    input.innerHTML='<option value="1">Male</option><option value="0">Female</option>';
  }else{
    input.type="number";input.min=i===0?"18":"0.0001";input.max=i===0?"120":"1000000";
    input.step=i===0?"1":"any";input.inputMode=i===0?"numeric":"decimal";
    input.placeholder=i<5?"Required":"Median";
  }
  input.autocomplete="off";input.required=i<5;input.id=spec.models.MLP.preprocess.fields[i];
  input.addEventListener("input",()=>update("Edited example"));
  label.appendChild(input);el("fields").appendChild(label);return input;
});
const reset=document.createElement("button");
reset.type="button";reset.className="reset";reset.textContent="Reset example";
reset.onclick=()=>loadExample(full);el("fields").appendChild(reset);
el("partial").onclick=()=>loadExample(partial);
function update(mode){
  el("mode").textContent=mode;
  const invalid=[];
  const values=nodes.map((input,i)=>{
    const v=input.value===""?null:Number(input.value);
    const valid=input.validity.valid && (v===null?i>=5:Number.isFinite(v));
    input.setAttribute("aria-invalid",String(!valid));
    if(!valid)invalid.push(fields[i][0]);
    return v;
  });
  const status=el("status");
  status.className=invalid.length?"error":"";
  for(const name of ["MLP","LR"]){
    const score=invalid.length?null:100*predict(values,name);
    el(name).textContent=score===null?"—":score.toFixed(1)+"%";
    el(name+"bar").style.width=(score??0)+"%";
  }
  el("fib").textContent=invalid.length?"—":fib4(values).toFixed(2);
  const n=values.filter(v=>v===null).length;
  status.textContent=invalid.length?"Check "+invalid.join(", ")+". Use whole ages from 18 to 120 and positive laboratory values.":n?"Development medians used for "+n+" missing "+(n===1?"test.":"tests."):"All 14 inputs supplied. Scores update as you edit.";
}
function loadExample(values){
  nodes.forEach((node,i)=>{node.value=values[i]??"";});
  update("Synthetic example");
}
loadExample(full);
</script></body></html>"""
html(page.replace("__MODEL__", json.dumps(params, allow_nan=False)), height=1060, scrolling=True)
