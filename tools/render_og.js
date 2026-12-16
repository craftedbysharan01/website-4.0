// Renders assets/og/<page>.jpg: 2x screenshot of the blog-style cover, downsampled to 1200x630 (crisp text).
const {chromium}=require('playwright');const fs=require('fs');const {execFileSync}=require('child_process');
(async()=>{const pages=JSON.parse(fs.readFileSync('tools/og-pages.json','utf8'));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/tools/og-template.html');await p.waitForTimeout(800);
fs.mkdirSync('/tmp/og2x',{recursive:true});
for(const m of pages){await p.evaluate(m=>{const c=document.getElementById('ogc');const i=c.querySelector('i');i.style.backgroundImage='url(../'+m.img+')';i.style.backgroundPosition=m.pos;
 const t=c.querySelector('.lg-cv__t');t.textContent=m.label;t.style.setProperty('font-size',(m.label.length>34?'6.2cqw':m.label.length>22?'7.4cqw':'8.4cqw'),'important');},m);
 await p.evaluate(m=>new Promise(r=>{const im=new Image();im.onload=im.onerror=r;im.src='../'+m.img}),m);await p.waitForTimeout(60);
 await p.screenshot({path:'/tmp/og2x/'+m.k+'.png',clip:{x:0,y:0,width:1200,height:630}});}
await b.close();
execFileSync('python3',['-c',`
import glob,os
from PIL import Image
for f in glob.glob('/tmp/og2x/*.png'):
  Image.open(f).convert('RGB').resize((1200,630),Image.LANCZOS).save('assets/og/'+os.path.basename(f)[:-4]+'.jpg',quality=92,optimize=True,progressive=True)
`],{stdio:'inherit'});console.log('rendered',pages.length)})();
