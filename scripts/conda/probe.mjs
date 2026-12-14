import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFile, writeFile, mkdir } from 'node:fs/promises';
import path from 'node:path';
import rough from 'roughjs';
import { Resvg } from '@resvg/resvg-js';
import pngjs from 'pngjs';
import { chromium } from 'playwright-core';
const [browserPath, out] = process.argv.slice(2);
await mkdir(out,{recursive:true});
const drawing=rough.generator().rectangle(5,5,50,36,{seed:17,fill:'#39836b'});
const paths=rough.generator().toPaths(drawing).map(p=>`<path d="${p.d}" stroke="${p.stroke}" stroke-width="${p.strokeWidth}" fill="${p.fill}"/>`).join('');
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="64" height="48">${paths}</svg>`;
const png=new Resvg(svg).render().asPng(); const decoded=pngjs.PNG.sync.read(png);
assert.equal(decoded.width,64); assert.ok(decoded.data.some((v,i)=>i%4===3 && v>0));
await writeFile(path.join(out,'rough-resvg.svg'),svg); await writeFile(path.join(out,'rough-resvg.png'),png);
const pageSource=`<!doctype html><body><script type="module">
import p5 from '/node_modules/p5/lib/p5.esm.js';
import * as THREE from '/node_modules/three/build/three.module.js';
import * as brush from '/node_modules/p5.brush/dist/brush.esm.js';
try {
 await new Promise(resolve=>new p5(p=>{p.setup=()=>{p.createCanvas(64,48);p.background(240);p.fill(35,110,80);p.rect(10,10,30,20);p.noLoop();if(p.get(15,15)[1]!==110)throw Error('p5 pixel');resolve();};}));
 const renderer=new THREE.WebGLRenderer({preserveDrawingBuffer:true});renderer.setSize(64,48);document.body.append(renderer.domElement);
 const scene=new THREE.Scene();scene.background=new THREE.Color('#eeeeee');scene.add(new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial({color:'#c05032'})));
 const camera=new THREE.PerspectiveCamera(50,64/48,.1,100);camera.position.z=3;renderer.render(scene,camera);
 const gl=renderer.getContext(),pixel=new Uint8Array(4);gl.readPixels(32,24,1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel);if(pixel[0]<150||pixel[1]>130)throw Error('Three pixel');
 brush.createCanvas(64,48,{id:'brush-probe',pixelDensity:1});brush.seed(17);brush.clear('#f0f0f0');brush.push();brush.translate(-32,-24);
 brush.noStroke();brush.noHatch();brush.fill('#39836b',200);brush.polygon([[10,10],[45,10],[45,35],[10,35]]);brush.pop();brush.render();
 const brushData=document.getElementById('brush-probe').toDataURL('image/png');
 window.result={p5:p5.VERSION,three:THREE.REVISION,p5Drawing:'passed',threeDrawing:'passed',brushDrawing:'passed',brushData,threePixel:[...pixel]};
} catch(error){window.failure=String(error);}
</script>`;
const server=createServer(async(req,res)=>{
  try {
    if(req.url==='/'){res.setHeader('Content-Type','text/html');res.end(pageSource);return;}
    const file=path.resolve(process.cwd(),'.'+req.url);
    if(!file.startsWith(path.join(process.cwd(),'node_modules')+path.sep)){res.writeHead(404);res.end();return;}
    res.setHeader('Content-Type','application/javascript');res.end(await readFile(file));
  }catch{res.writeHead(404);res.end();}
});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve)); let browser;
try {
 browser=await chromium.launch({executablePath:browserPath,headless:true,args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const page=await browser.newPage({viewport:{width:180,height:160}});const errors=[];page.on('pageerror',e=>errors.push(String(e)));
 await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.waitForFunction(()=>window.result||window.failure,{},{timeout:30000});
 const result=await page.evaluate(()=>({result:window.result,failure:window.failure}));assert.deepEqual(errors,[]);assert.equal(result.failure,undefined);assert.ok(result.result);
 const brushPixels=pngjs.PNG.sync.read(Buffer.from(result.result.brushData.split(',')[1],'base64'));
 assert.ok(Array.from({length:64*48},(_,i)=>brushPixels.data[i*4+1]-brushPixels.data[i*4]>15).filter(Boolean).length>100);
 await writeFile(path.join(out,'p5-brush.png'),Buffer.from(result.result.brushData.split(',')[1],'base64'));delete result.result.brushData;
 await page.screenshot({path:path.join(out,'p5-three.png')});console.log(JSON.stringify({roughjs:'drawing-passed',resvg:'drawing-readback-passed',...result.result,browser:browser.version()}));
} finally {await browser?.close();server.closeAllConnections();await new Promise(resolve=>server.close(resolve));}
