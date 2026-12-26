globalThis.document={createElementNS:()=>({addEventListener(){},removeEventListener(){},set src(v){}})};
import fs from 'fs';
const {Tree,TreePreset}=await import('@dgreenheck/ez-tree');
const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
console.log(Object.keys(TreePreset));
const jobs=[['ash_a','Ash Medium',11],['ash_b','Ash Large',29],['aspen_a','Aspen Medium',7],['aspen_b','Aspen Large',19],['aspen_c','Aspen Small',5],['oak_a','Oak Medium',3],['oak_b','Oak Large',41],['pine_a','Pine Medium',8],['pine_b','Pine Large',21],['pine_c','Pine Small',4],['bush_a','Bush 1',2],['bush_b','Bush 2',6],['bush_c','Bush 3',9]];
for(const [n,p,seed] of jobs){const t=new Tree();t.loadPreset(p);t.options.seed=seed*137;t.generate();
 const g=o=>{const a=o.geometry;return{p:Array.from(a.attributes.position.array,x=>+x.toFixed(3)),u:Array.from(a.attributes.uv.array,x=>+x.toFixed(4)),i:Array.from(a.index.array)}};
 const b=g(t.branchesMesh),l=g(t.leavesMesh);
 fs.writeFileSync(`${out}/${n}.json`,JSON.stringify({b,l,leaf:t.options.leaves.type,bark:t.options.bark.type}));
 let mx=0;for(let i=1;i<b.p.length;i+=3)mx=Math.max(mx,b.p[i]);console.log(n,'h',mx,'btri',b.i.length/3,'ltri',l.i.length/3,t.options.leaves.type,t.options.bark.type)}
