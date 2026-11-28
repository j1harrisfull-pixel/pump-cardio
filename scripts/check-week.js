// Validate week files with the app's own validator (the same code the phone runs). Used by scripts/check-week.sh.
// node scripts/check-week.js [weeks/2026-11-23.json …]   (no arguments: every weeks/*.json)
"use strict";
const fs=require("fs"),path=require("path"),vm=require("vm");
const root=path.join(__dirname,"..");
const all=fs.readdirSync(path.join(root,"weeks")).filter(f=>/^\d{4}-\d\d-\d\d\.json$/.test(f)).map(f=>path.join("weeks",f)).sort();
const targets=process.argv.slice(2).length?process.argv.slice(2):all;
let api=null;
const src=fs.readFileSync(path.join(root,"src","app.js"),"utf8").replace(/^\s*<script>/,"").replace(/<\/script>[\s\S]*$/,"");
const ctx={CHECKWEEK:a=>{api=a;},console,Date,JSON,Math,Object,Array,String,Number,RegExp,Error,parseInt,parseFloat,isNaN};
ctx.window=ctx;ctx.self=ctx;
vm.createContext(ctx);vm.runInContext(src,ctx,{filename:"src/app.js"});
if(!api){console.error("check-week: could not load the validator from src/app.js");process.exit(2);}
const read=f=>{const t=fs.readFileSync(path.isAbsolute(f)?f:path.join(root,f),"utf8");return JSON.parse(t);};
let bad=0;
for(const f of targets){
  const name=path.basename(f,".json");let w;
  try{w=read(f);}catch(e){console.log(`✗ ${f}: not valid JSON (${e.message})`);bad++;continue;}
  // load every other week first, the way the phone does, so a session id used twice is caught
  api=null;vm.runInContext(src,ctx,{filename:"src/app.js"});
  for(const o of all){if(path.basename(o,".json")===name)continue;try{api.applyWeek(read(o),"live");}catch(e){}}
  const errs=[];if(w&&w.week!==name)errs.push(`file name ${name}.json does not match "week": "${w&&w.week}"`);
  const r=api.validateWeek(JSON.parse(JSON.stringify(w)));errs.push(...r.errors);
  if(errs.length){bad++;console.log(`✗ ${f}`);errs.forEach(m=>console.log("   error: "+m));}
  else console.log(`✓ ${f} · ${r.info.sess} sessions · ${r.info.days} days · ${r.info.how} How-to entries`);
  (r.warnings||[]).forEach(m=>console.log("   warning: "+m));
}
process.exit(bad?1:0);
