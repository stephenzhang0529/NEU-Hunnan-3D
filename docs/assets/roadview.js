(()=>{
'use strict';
const $=v=>document.getElementById(v),plan=window.ROAD_PLAN,plot=$('plot'),canvas=$('canvas'),layers=$('layers'),extent=plan.wide,H=extent*.5,choices=$('cross');
const names=['文管学馆南侧','文管学馆南侧','文管学馆东南','图书馆西南','图书馆东南','生命学馆西南','生命学馆南侧','南环东口','南环至食堂','食堂东侧','学生中心西侧','图书馆西路','图书馆东路','东环南口','一教东侧','西门北侧','西门南侧','文管停车区','西北转弯','东门北侧','东门南侧','五号宿舍东北','东区支路转角','西门东侧','风雨操场南侧','北广场西侧','北广场西南','北广场东南','西区公寓东南','学生中心西南','一教南弯','学生中心东南'];
const palette={shore:'#0e8992',streets:'#354451',walk:'#d99474',retained:'#b07459',parking:'#5b6759',roads:'#354451',other:'#fffefa',yellow:'#ffd156',crossing:'#ffffff',cityline:'#fffefa',cityyellow:'#ffd156'};
const ns=canvas.namespaceURI;
function add(type,attrs){
 const obj=document.createElementNS(ns,type);
 for(const [k,v]of Object.entries(attrs))obj.setAttribute(k,v);
 layers.append(obj);return obj;
}
for(const [k,v]of Object.entries(palette)){
 const paint=['other','yellow','crossing','cityline','cityyellow'].includes(k);
 add('path',{id:k,d:plan.regions[k],fill:v,stroke:v,'stroke-width':paint?(k==='crossing'?'.55':'.21'):'.48','fill-opacity':paint?1:.89});
}
for(const [k,items]of Object.entries(plan.hardware)){
 const radius=k==='lamp'?.62:.45;
 const d=items.map(([x,y])=>`M${x-radius},${y}a${radius},${radius} 0 1 1 ${2*radius},0a${radius},${radius} 0 1 1 ${-2*radius},0z`).join('');
 add('path',{id:k,d,fill:k==='lamp'?'#6ee7fc':'#d69ee5',stroke:'#282428','stroke-width':.6});
}
const inputs=Array.from(document.querySelectorAll('[data-section]'));
function layersOn(){
 for(const opt of inputs){
  for(const id of opt.dataset.section.split(' '))$(id).style.display=opt.checked?'':'none';
 }
 $('target').style.visibility=$('sites').style.display==='none'?'hidden':'';
 $('clearLayers').textContent=inputs.some(e=>e.checked)?'仅看底图':'恢复图层';
 layers.style.opacity=+($('opacity').value)/100;
 $('background').style.opacity=+($('intensity').value)/100;
}
$('clearLayers').onclick=()=>{
 const enable=!inputs.some(e=>e.checked);
 for(const opt of inputs)opt.checked=enable&&opt.defaultChecked;
 layersOn();
};
for(const i of [...inputs,$('opacity'),$('intensity')])i.oninput=layersOn;
let z=1,X=H,Y=H,active=0;
const pinch=new Map();
let drag=null;
const clamp=(t,l,h)=>Math.min(h,Math.max(t,l));
const circles=[];
const label=n=>String(n).padStart(2,'0')+' · '+names[n-1];
choices.add(new Option('全校路网',0));
for(const [n,x,y]of plan.points){
 const b=document.createElement('button');
 b.type='button';b.className='dot';b.title=label(n);b.textContent=n;
 b.setAttribute('aria-label',label(n));b.onclick=()=>pick(n);
 $('sites').append(b);circles.push([b,n,H+x,H-y]);
 choices.add(new Option(label(n),n));
}
const quickButtons=new Map();
for(const [key,title] of plan.places){
 const b=document.createElement('button');
 b.type='button';b.textContent=title;b.dataset.place=key;
 b.onclick=()=>{ if(location.hash==='#'+key)fromHash();else location.hash=key; };
 $('places').append(b);quickButtons.set(key,b);
}
function markChoice(key){
 for(const [k,b] of quickButtons)b.setAttribute('aria-pressed',k===key?'true':'false');
}
const setLevel=()=>{
 const w=extent/z,left=clamp(X-w/2,0,extent-w),top=clamp(Y-w/2,0,extent-w);
 X=left+w/2;Y=top+w/2;
 // At overview scale accent thin strokes. At street scale use the true footprint.
 const fine=clamp((w-220)/850,0,1);
 for(const k of Object.keys(palette)){
  const isPaint=['other','yellow','cityline','cityyellow'].includes(k);
  $(k).setAttribute('stroke-width',String(fine*(k==='crossing'?.535:isPaint?.206:.445)));
 }
 canvas.setAttribute('viewBox',`${left} ${top} ${w} ${w}`);
 for(const [b,n,px,py] of circles){
  const x=(px-left)/w,y=(py-top)/w;
  b.hidden=x<0||x>1||y<0||y>1;
  b.classList.toggle('big',w<240);
  b.style.left=(100*x)+'%';b.style.top=(100*y)+'%';
  if(active===n)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current');
  // Move detailed labels off the stripes when zoomed into a single intersection.
  if(w<210){
   b.style.marginTop=(-9.6*plot.clientWidth/w)+'px';
   b.style.opacity='.94';
  }else {b.style.marginTop='0';b.style.opacity='1';}
 }
 const n=[200,100,50,20,10,5,2,1].find(f=>f<w*.225)||1;
 $('ruler').style.width=(n*100/w)+'%';$('ruler').textContent=n+' m';
 $('level').textContent=(Math.round(z*10)/10)+'×';
};
function slope(n){
 const box=$('sectionPlot'),out=$('graph'),source=plan.profiles;
 box.hidden=!n||!source;out.replaceChildren();
 if(box.hidden)return;
 const traces=source.heights_mm[n-1],values=traces.flat(),info=plan.points[n-1];
 const hi=Math.ceil(Math.max(...values,40)/10)*10;
 const low=Math.floor(Math.min(0,...values)/10)*10;
 const y=h=>70-55*(h-low)/(hi-low);
 const x=i=>27+i*267/(traces[0].length-1);
 const end=(source.start_mm+source.step_mm*(traces[0].length-1))/1000;
 const origin=x(-source.start_mm/source.step_mm);
 for(const side of [0,1]){
  const [a,b]=info[7+side],angle=Math.atan2(b-info[2],a-info[1]);
  const dir=['东','东北','北','西北','西','西南','南','东南'][(Math.round(angle*4/Math.PI)+8)%8];
  const group=document.createElement('figure');
  const cap=document.createElement('figcaption');
  cap.textContent=dir+'侧 · '+(side?'B':'A');
  const label=document.createElement('span');
  const center=traces[side*3+1];
  label.textContent='中线末端 '+center.at(-1).toFixed(1)+' mm';
  cap.append(label);
  const graph=document.createElementNS(ns,'svg');
  graph.setAttribute('viewBox','0 0 303 91');graph.setAttribute('role','img');
  graph.setAttribute('aria-label',dir+'侧三条剖面，高度范围 '+low+' 至 '+hi+' 毫米');
  function g(tag,attrs,txt=''){
   const obj=document.createElementNS(ns,tag);
   for(const [key,value]of Object.entries(attrs))obj.setAttribute(key,value);
   obj.textContent=txt;graph.append(obj);
  }
  g('path',{d:'M27 15H294 M27 '+y(0)+'H294 M'+origin+' 9V72',stroke:'#bdb9b0','stroke-width':.8,'stroke-dasharray':'3 2'});
  for(const h of [hi,0])g('text',{x:20,y:y(h)+3,'text-anchor':'end'},String(h));
  g('text',{x:origin,y:86,'text-anchor':'middle'},'0');
  g('text',{x:294,y:86,'text-anchor':'end'},end.toFixed(2)+' m');
  for(const idx of [0,2,1]){
   const pts=traces[3*side+idx].map((v,i)=>x(i).toFixed(2)+','+y(v).toFixed(2)).join(' ');
   g('polyline',{points:pts,fill:'none',stroke:idx===1?'#933716':'#2a797d','stroke-width':idx===1?'2.25':'1.65','stroke-dasharray':idx===1?'none':idx===2?'4 3':'1 2','stroke-linejoin':'round'});
  }
  group.append(cap,graph);out.append(group);
 }
}
function focusOn(n){
 slope(n);
 active=n;choices.value=String(n);markChoice(null);
 const target=$('target');
 if(n===0){
  z=1;X=Y=H;target.setAttribute('display','none');
  $('statistics').textContent='校内路网取样 '+plan.points.length+' 处横道，共 '+plan.points.reduce((a,p)=>a+p[3],0)+' 道白条。另有西门门前白条和校外过街标线。';
 }else{
  const [,x,y,bars,deg,w,across]=plan.points[n-1];
  z=17;X=H+x;Y=H-y;
  target.removeAttribute('display');target.setAttribute('transform',`translate(${X} ${Y})`);
  $('statistics').textContent=`两端中线取样点相距约 ${across.toFixed(1)} 米，经过 ${bars} 道白条。两侧各取 3 条接坡剖面，合计 6 条。`;
 }
 setLevel();
}
function zoom(factor,u=.5,v=.5){
 const z1=clamp(z*factor,1,64);
 X+=(u-.5)*extent*(1/z-1/z1);Y+=(v-.5)*extent*(1/z-1/z1);
 z=z1;setLevel();
}
function pick(n){
 focusOn(n);
 try{history.replaceState(null,'','#'+n);}catch(e){}
}
choices.onchange=()=>pick(+choices.value);
$('nextPoint').onclick=()=>pick(active%plan.points.length+1);
$('prevPoint').onclick=()=>pick(active<=1?plan.points.length:active-1);
$('zoomin').onclick=()=>zoom(1.8);
$('zoomout').onclick=()=>zoom(1/1.8);
$('reset').onclick=()=>pick(0);
plot.addEventListener('wheel',e=>{
 if(e.metaKey||e.ctrlKey)return;
 e.preventDefault();
 const r=plot.getBoundingClientRect();
 zoom(Math.exp(-clamp(e.deltaY*(e.deltaMode===1?16:1),-220,220)*.003),(e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height);
},{passive:false});
function span(){
 const [[x0,y0],[x1,y1]]=Array.from(pinch.values());
 return Math.hypot(x0-x1,y0-y1)||1;
}
plot.onpointerdown=e=>{
 if(e.target.closest('button')||e.button!==0)return;
 plot.setPointerCapture(e.pointerId);pinch.set(e.pointerId,[e.clientX,e.clientY]);
 if(pinch.size===2)drag={span:span()};
 else if(pinch.size===1)drag={x:e.clientX,y:e.clientY,X,Y};
};
plot.onpointermove=e=>{
 if(!drag||!pinch.has(e.pointerId))return;
 pinch.set(e.pointerId,[e.clientX,e.clientY]);
 if(pinch.size===2&&drag.span){
  const d=span(),[[x0,y0],[x1,y1]]=Array.from(pinch.values()),r=plot.getBoundingClientRect();
  zoom(d/drag.span,((x0+x1)/2-r.left)/r.width,((y0+y1)/2-r.top)/r.height);drag.span=d;
 }else if(pinch.size===1&&!drag.span){
  X=drag.X-(e.clientX-drag.x)*extent/plot.clientWidth/z;
  Y=drag.Y-(e.clientY-drag.y)*extent/plot.clientHeight/z;setLevel();
 }
};
plot.onpointerup=plot.onpointercancel=e=>{pinch.delete(e.pointerId);drag=null;};
plot.onkeydown=e=>{
 if(e.target!==plot)return;
 const step=extent/z*.13;
 switch(e.key){
 case 'ArrowUp':Y-=step;break;
 case 'ArrowDown':Y+=step;break;
 case 'ArrowLeft':X-=step;break;
 case 'ArrowRight':X+=step;break;
 case '+':case '=':zoom(1.8);break;
 case '-':zoom(1/1.8);break;
 case '0':pick(0);break;
 default:return;
 }
 setLevel();e.preventDefault();
};
let aerial=null;
function background(){
 const source=$('base').value;
 const bg=$('background');bg.style.display=source==='off'?'none':'';
 if(source==='off')return;
 bg.setAttribute('href',source==='local'&&aerial?aerial:source==='before'?'before/414.webp':'views/414.webp');
}
$('base').onchange=background;
$('file').onchange=e=>{
 const f=e.target.files?.[0];
 if(!f)return;
 const notify=s=>{$('fileNote').textContent=s;};
 if(!/^image\/(jpeg|png|webp)$/.test(f.type)){notify('请选择 JPEG、PNG 或 WebP 静态影像。');return;}
 const candidate=URL.createObjectURL(f),temp=new Image();
 temp.onerror=()=>{URL.revokeObjectURL(candidate);notify('无法读取该影像。');};
 temp.onload=()=>{
  if(temp.naturalWidth!==temp.naturalHeight){
   URL.revokeObjectURL(candidate);notify('原始底图必须是未裁边的正方形，当前图片与模型范围不符。');return;
  }
  if(aerial)URL.revokeObjectURL(aerial);
  aerial=candidate;
  $('localChoice').disabled=false;$('base').value='local';background();
  notify('已使用本机图片，宽度为 '+temp.naturalWidth+' 像素。');
 };
 temp.src=candidate;
};
new ResizeObserver(setLevel).observe(plot);
function fromHash(){
 const token=location.hash.substring(1);
 const row=plan.places.find(p=>p[0]===token);
 if(row){
  const [key,title,x,y,size,note]=row;
  active=0;choices.value="0";markChoice(key);slope(0);
  z=extent/size;X=H+x;Y=H-y;
  $('target').setAttribute('display','none');$('statistics').textContent=note;
  setLevel();return;
 }
 const n=Number(token);
 focusOn(Number.isInteger(n)&&n>=1&&n<=plan.points.length?n:0);
}
window.addEventListener('hashchange',fromHash);
layersOn();background();fromHash();
})();
