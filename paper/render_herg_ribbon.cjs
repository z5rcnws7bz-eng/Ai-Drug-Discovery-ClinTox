// Scientific rendering from experimental coordinates; requires Playwright and a WebGL-capable browser.
const path=require('path');
const root=path.resolve(__dirname,'..');
const {chromium}=require('/Users/romano/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs');
(async()=>{
const browser=await chromium.launch({headless:true,args:['--enable-webgl','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page=await browser.newPage({viewport:{width:1300,height:1300},deviceScaleFactor:2});
await page.setContent('<html><body style="margin:0;background:white"><div id="protein" style="width:1300px;height:1300px;position:relative;"></div></body></html>');
await page.addScriptTag({path:path.join(root,'paper/vendor/3Dmol-min.js')});
console.log(await page.evaluate(cif=>{
 const v=$3Dmol.createViewer('protein',{backgroundColor:'white',antialias:true});
 const m=v.addModel(cif,'cif');const chains=[...new Set(m.selectedAtoms({}).map(a=>a.chain))];
 chains.forEach((c,i)=>v.setStyle({chain:c},{cartoon:{color:['#0053D6','#65CBF3','#FFDB13','#FF7D45'][i%4],arrows:true}}));
 v.zoomTo(); v.rotate(90,'x');v.render();window.viewer=v;
 return {chains, atoms:m.selectedAtoms({}).length};
},fs.readFileSync(path.join(root,'data/structures/5VA2-assembly1.cif'),'utf8')));
let png=await page.evaluate(()=>window.viewer.pngURI());
fs.writeFileSync(path.join(root,'figures/herg_ribbon_side.png'),Buffer.from(png.split(',')[1],'base64'));
await page.evaluate(()=>{window.viewer.rotate(-90,'x');window.viewer.render();});
let top=await page.evaluate(()=>window.viewer.pngURI());
fs.writeFileSync(path.join(root,'figures/herg_ribbon_top.png'),Buffer.from(top.split(',')[1],'base64'));
await browser.close();console.log('Rendered experimental hERG assembly.');
})();
