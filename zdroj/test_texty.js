// Ověří, že všechny jazyky v hra.src.html mají stejné klíče jako angličtina. Spuštění: node test_texty.js
const fs=require('fs'),path=require('path');
const s=fs.readFileSync(path.join(__dirname,'hra.src.html'),'utf8'),js=id=>s.match(new RegExp(`<script id="${id}">([\\s\\S]*?)</script>`))[1];
const{TD,TEXTS}=new Function(js('sim')+js('texty')+';return{TD,TEXTS}')();
// čeština bere názvy z pravidel, takže je tu doplníme stejně jako hra
const pair=o=>Object.fromEntries(Object.entries(o).map(([k,q])=>[k,[q.n,q.d||'']]));
Object.assign(TEXTS.cs,{towers:pair(TD.TOWERS),foes:pair(TD.FOES),diff:Object.fromEntries(Object.entries(TD.DIFF).map(([k,q])=>[k,q.n]))});
let bad=0;const err=m=>{bad++;console.error(m)};
function cmp(a,b,p){if(typeof a!==typeof b)return err(`${p}: chybí nebo má jiný typ`);
 if(typeof a==='function'){if(a.length!==b.length)err(`${p}: jiný počet parametrů`)}
 else if(a&&typeof a==='object')for(const k of new Set([...Object.keys(a),...Object.keys(b)]))cmp(a[k],b[k],`${p}.${k}`)}
for(const l in TEXTS)if(l!=='en')cmp(TEXTS.en,TEXTS[l],l);
for(const[,k]of s.matchAll(/\bTR\.(\w+)/g))if(!(k in TEXTS.en))err(`TR.${k}: hra ho používá, ale v textech není`);
for(const[,k]of s.matchAll(/data-t="(\w+)"/g))if(!(k in TEXTS.en))err(`data-t ${k}: v textech není`);
console.log(bad?`Chyb: ${bad}`:`V pořádku: ${Object.keys(TEXTS).join(', ')}`);process.exit(bad?1:0);
