import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';import {textureCompress,dequantize} from '@gltf-transform/functions';import {MeshoptDecoder} from 'meshoptimizer';import sharp from 'sharp';import fs from 'fs';import path from 'path';
const src=process.argv[2],out=process.argv[3];fs.mkdirSync(out,{recursive:true});await MeshoptDecoder.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder});
for(const f of fs.readdirSync(src).filter(f=>f.endsWith('.js')&&!f.includes('-lite'))){
 const t=fs.readFileSync(path.join(src,f),'utf8');const m=t.match(/["'`]([A-Za-z0-9+/=]{100,})["'`]/);if(!m){console.log('skip',f,t.slice(0,80));continue}
 const doc=await io.readBinary(new Uint8Array(Buffer.from(m[1],'base64')));
 await doc.transform(dequantize(),textureCompress({encoder:sharp,targetFormat:'png'}));
 for(const e of doc.getRoot().listExtensionsUsed()) if(/meshopt|quant|webp/i.test(e.extensionName)) e.dispose();
 const n=f.replace('.js','');await io.write(path.join(out,n+'.glb'),doc);
 if(/^(wall|floor|fabric|timber)\./.test(n)){for(const mt of doc.getRoot().listMaterials()){for(const [k,g] of [['color','getBaseColorTexture'],['normal','getNormalTexture'],['orm','getMetallicRoughnessTexture']]){const x=mt[g]();if(x)fs.writeFileSync(path.join(out,`${n}.${k}.png`),x.getImage())}}}
}
