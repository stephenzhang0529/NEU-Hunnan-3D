(()=>{
'use strict';
const $=id=>document.getElementById(id);
const atlas=window.ATLAS,photos=atlas.views;
const byId=new Map(photos.map(q=>[q.id,q]));
const numbers=photos.map(q=>q.id),compares=photos.filter(q=>q.compare).map(q=>q.id);
const areas=Array.from(new Set(atlas.subjects.map(s=>s.area)));
const captions=photos.map(q=>atlas.subjects[q.subject]);
const subject=q=>atlas.subjects[q.subject],safe=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const nn=(id,n=3)=>String(id).padStart(n,'0');
const path=(q,dir='views')=>`${dir}/${nn(q.id,2)}.${dir==="thumbs"?"jpg":"webp"}`;
const icon=n=>`<svg aria-hidden="true"><use href="#s-${n}"/></svg>`;
const limit=(n,a,b)=>Math.min(b,Math.max(a,n));
const stage=$('stage'),frame=$('frame'),strip=$('strip');
let page='',mode='tour',route=0,current=null, ids=[], index=0, imgSerial=0, stripKey='', mapReady=false;
let filter='', priorHash='',lastPlain='',lastCompare='',gridScroll=0,gridMounted=false;
const compareMode=()=>mode==='compare';
const hashFor=id=> mode==='tour'? `#tour/${route}/${id}`: mode==='all'?`#${id}`:`#${mode}/${id}`;
function move(n){if(ids.length) location.hash=hashFor(ids[(index+n+ids.length)%ids.length]);}
function setPage(which){
 for (const id of ['viewer','archive','map']) $(id).hidden=which!==id;
 const active=which==='viewer'?(compareMode()?'compare':'view'):which==='archive'?'grid':'map';
 for(const a of document.querySelectorAll('[data-nav]')){
  if(a.dataset.nav===active)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
  if(a.dataset.nav==='view')a.href=lastPlain||'#tour/0/60';
  if(a.dataset.nav==='compare')a.href=lastCompare||'#compare/389';
 }
 if(page!==which){
  if(page==='archive')gridScroll=window.scrollY;
  if(which!=='viewer'&&isFull())exitFull();
  if(which!=='archive')window.scrollTo(0,0);
 }
 page=which;
}
function options(){
 const o=atlas.walks.map((w,k)=>w.ids.length?`<option value="tour/${k}">${safe(w.title)}</option>`:'');
 $('walk').innerHTML=`<optgroup label="游览路线">${o.join('')}</optgroup>
 <optgroup label="图集"><option value="all">全部机位</option><option value="area">${safe(subject(current).area)}</option>
 <option value="compare">前后对照</option></optgroup>`;
 $('walk').value=mode==='tour'?`tour/${route}`:mode;
}
function navigate(){
 if(!photos.length)return;
 const part=location.hash.slice(1).split('/');
 if(part[0]==='grid'){
  setPage('archive');return archive(part);
 }
 if(part[0]==='map'){
  setPage('map');return map(byId.get(Number(part[1])));
 }
 mode=['tour','compare','area','all'].includes(part[0])?part[0]:/^[0-9]+$/.test(part[0])?'all':'tour';
 const proposed=mode==='tour'?part[2]:(part[1]||part[0]);
 const target=byId.get(Number(proposed));
 if(mode==='tour'){
  route=atlas.walks[Number(part[1])]?.ids.length?Number(part[1]):0;
  ids=atlas.walks[route].ids;
 }else if(mode==='area'&&target)ids=photos.filter(q=>subject(q).area===subject(target).area).map(q=>q.id);
 else if(mode==='compare')ids=compares;
 else {ids=numbers;mode='all';}
 if(!ids.length){ids=numbers;mode='all';}
 index=target&&ids.includes(target.id)?ids.indexOf(target.id):0;
 const old=current;
 current=byId.get(ids[index]);
 if(compareMode()){
  if(page==='viewer'&&old?.id===current.id&&priorHash&&!priorHash.startsWith('#compare'))lastPlain=priorHash;
  lastCompare=hashFor(current.id);
 }else lastPlain=hashFor(current.id);
 priorHash=hashFor(current.id);
 setPage('viewer');
 options();
 $('position').textContent=nn(index+1,2)+' / '+nn(ids.length,2);
 $('routeLabel').textContent=mode==='tour'?atlas.walks[route].subtitle:
  mode==='compare'?'拖动分隔线查看同机位变化':mode==='area'?subject(current).area+' · 按机位编号排列':'按机位编号排列';
 $('compare').hidden=!current.compare;
 $('compare').setAttribute('aria-pressed',String(compareMode()));
 $('compare').querySelector('span').textContent=compareMode()?'单图':'前后对照';
 $('direct').href=path(current);$('direct').title='打开本版全分辨率 WebP 图片';
 $('toMap').hidden=current.xy.some(r=>r<0||r>100);
 document.title=current.title+' ｜ 东北大学浑南校区';
 describe(current);
 showPhoto(current);
 reel();
}
function describe(q){
 const s=subject(q),parts=q.title.split(' · '),title=parts.at(-1);
 const subtitle=[...new Set([parts[0],s.head])].filter(t=>t!==title&&t!==s.area);
 const refs=s.refs.map(idx=>{
  const [label,url]=atlas.refs[idx];
  return `<a href="${safe(url)}" target="_blank" rel="noreferrer" title="${safe(label)}">${safe(label)}${icon('external')}</a>`;
 }).join('');
 $('caption').innerHTML=`<div class="eyebrow"><span>NO. ${nn(q.id)}</span><a href="#grid/${areas.indexOf(s.area)}">${safe(s.area)}</a></div>
 <h1>${safe(title)}</h1>${subtitle.length?`<p class="subhead">${safe(subtitle.join(' · '))}</p>`:''}
 <p class="copy">${safe(s.body)}</p><p class="bound">${safe(s.bound)}</p>
 <div class="sources" aria-label="资料来源">${refs}</div>`;
 $('meta').innerHTML=`<div><span class="measure">${q.wh[0]} × ${q.wh[1]}</span><b class="measure">${q.ortho?'正射投影':q.lens+' mm'}</b><span>Cycles${q.edition?' · '+safe(q.edition):''}</span></div>
 <div><a href="#area/${q.id}">${icon('grid')} 看${safe(s.area)}全组</a>
 ${compareMode()?`<a href="${path(q,'before')}" target="_blank" rel="noopener">旧版大图 ${icon('external')}</a>`:'<a href="review/references.html">实景依据 '+icon('external')+'</a>'}</div>`;
 $('story').scrollTop=0;
}
function showPhoto(q){
 const serial=++imgSerial;
 const status=$('imageState'),photo=$('photo'),prior=$('prior');
 $('poster').src=path(q,'thumbs');photo.hidden=true;prior.hidden=true;
 status.hidden=true;
 $('divider').hidden=!compareMode();
 $('slider').value=50;
 resetFit();fitFrame();
 const timer=setTimeout(()=>{if(serial===imgSerial){status.textContent='载入大图…';status.hidden=false;}},660);
 function load(target,dir,alt){
  target.alt=alt;
  const src=path(q,dir);
  return new Promise((resolve,reject)=>{
   const im=new Image();
   im.onload=()=>{if(serial===imgSerial){target.src=src;target.hidden=false;}resolve();};
   im.onerror=()=>reject(src);im.src=src;
  });
 }
 const waits=[load(photo,'views',q.title)];
 if(compareMode())waits.push(load(prior,'before','第六版 · '+q.title));
 else prior.removeAttribute('src');
 Promise.all(waits).then(()=>{
  if(serial===imgSerial){status.hidden=true;applyTransform();}
 }).catch(()=>{
  if(serial===imgSerial){status.textContent='大图未载入，请检查图集文件';status.hidden=false;}
 }).finally(()=>clearTimeout(timer));
}
function reel(){
 const key=mode==='tour'?mode+route:mode==='area'?mode+subject(current).area:mode;
 if(key!==stripKey){
  strip.innerHTML=ids.map(id=>{
   const q=byId.get(id);
   return `<a class="tile" data-i="${id}" href="${hashFor(id)}" title="${safe(q.title)}" aria-label="${nn(id)} ${safe(q.title)}"><img alt="" loading="lazy" src="${path(q,'thumbs')}"><span class="fnum">${nn(id)}</span></a>`;
  }).join('');
  stripKey=key;
 }
 strip.querySelector('[aria-current]')?.removeAttribute('aria-current');
 const active=strip.querySelector(`[data-i="${current.id}"]`);
 active.setAttribute('aria-current','true');
 const x=active.offsetLeft-strip.offsetLeft;
 const pad=5;
 if(x-pad<strip.scrollLeft || x+active.clientWidth+pad>strip.scrollLeft+strip.clientWidth)
  strip.scrollLeft=Math.max(0,x-(strip.clientWidth-active.clientWidth)/2);
}
$('stripPrev').onclick=()=>strip.scrollBy({left:-strip.clientWidth*.84,behavior:'smooth'});
$('stripNext').onclick=()=>strip.scrollBy({left:strip.clientWidth*.84,behavior:'smooth'});
$('prev').onclick=()=>move(-1);
$('next').onclick=()=>move(1);
$('walk').onchange=e=>{
 const value=e.target.value;
 if(value==='all')location.hash='#'+current.id;
 else if(value==='area')location.hash='#area/'+current.id;
 else if(value==='compare')location.hash='#compare/'+(current.compare?current.id:compares[0]);
 else location.hash='#'+value+'/'+atlas.walks[+value.split('/')[1]].ids[0];
};
$('compare').onclick=()=>{location.hash=compareMode()?(lastPlain.endsWith('/'+current.id)||lastPlain==='#'+current.id?lastPlain:'#'+current.id):'#compare/'+current.id;};
$('toMap').onclick=()=>{location.hash='#map/'+current.id;};
let scale=1,x=0,y=0;
const slider=$('slider');
function resetFit(){scale=1;x=0;y=0;applyTransform();}
function fitFrame(){
 if(!current||page!=='viewer')return;
 const a=current.wh[0]/current.wh[1],w=Math.min(stage.clientWidth,stage.clientHeight*a);
 frame.style.width=w+'px';frame.style.height=w/a+'px';
 applyTransform();
}
function applyTransform(){
 const dx=frame.clientWidth*(scale-1)/2,dy=frame.clientHeight*(scale-1)/2;
 x=limit(x,-dx,dx);y=limit(y,-dy,dy);
 $('scene').style.transform=`translate(${x}px,${y}px) scale(${scale})`;
 stage.classList.toggle('zoomed',scale>1);
 $('fit').textContent=Math.round(scale*100)+'%';
 $('minus').disabled=scale<=1;$('plus').disabled=scale>=8;
 if(compareMode()){
  const value=+slider.value;
  $('divider').style.setProperty('--cut',value+'%');
  // Clip only the earlier rendering. The split stays aligned to the screen when the images move.
  const split=limit((value-50-100*x/Math.max(1,frame.clientWidth))/scale+50,0,100);
  $('prior').style.clipPath=`inset(0 ${100-split}% 0 0)`;
 }
}
function zoomBy(f,cx,cy){
 const rect=frame.getBoundingClientRect();
 const px=(cx??(rect.left+rect.width/2))-rect.left-rect.width/2;
 const py=(cy??(rect.top+rect.height/2))-rect.top-rect.height/2;
 const next=limit(scale*f,1,8);
 x=px-(px-x)*next/scale;y=py-(py-y)*next/scale;
 scale=next;applyTransform();
}
function setCut(clientX){
 const rect=frame.getBoundingClientRect();
 slider.value=limit(100*(clientX-rect.left)/rect.width,0,100);
 applyTransform();
}
slider.oninput=applyTransform;
$('fit').onclick=resetFit;
$('minus').onclick=()=>zoomBy(1/1.5);
$('plus').onclick=()=>zoomBy(1.5);
frame.addEventListener('wheel',e=>{
 if(e.ctrlKey||e.metaKey)return;
 e.preventDefault();zoomBy(Math.exp(-limit(e.deltaY*(e.deltaMode===1?16:1),-200,200)*.0028),e.clientX,e.clientY);
},{passive:false});
frame.ondblclick=e=>{
 if(e.target===slider)return;
 if(scale>1)resetFit();else zoomBy(2.5,e.clientX,e.clientY);
};
let drag=null;
const fingers=new Map();
function span(){
 const a=Array.from(fingers.values());
 return Math.hypot(a[1][0]-a[0][0],a[1][1]-a[0][1])||1;
}
frame.addEventListener('pointerdown',e=>{
 if(e.button!==0)return;
 fingers.set(e.pointerId,[e.clientX,e.clientY]);
 frame.setPointerCapture(e.pointerId);
 if(fingers.size===2){
  drag={action:'pinch',dist:span()};return;
 }
 if(fingers.size>2)return;
 const action=compareMode()&&(e.target===slider||scale===1)?'cut':scale>1?'pan':'swipe';
 drag={action,x0:e.clientX,y0:e.clientY,x,y};
 if(action==='cut'){
  e.preventDefault();slider.focus({preventScroll:true});setCut(e.clientX);
 }
 if(action==='pan')frame.classList.add('dragging');
});
frame.addEventListener('pointermove',e=>{
 if(!drag||!fingers.has(e.pointerId))return;
 fingers.set(e.pointerId,[e.clientX,e.clientY]);
 if(drag.action==='cut')setCut(e.clientX);
 if(drag.action==='pan'){
  x=drag.x+e.clientX-drag.x0;y=drag.y+e.clientY-drag.y0;applyTransform();
 }
 if(drag.action==='pinch'&&fingers.size===2){
  const d=span();
  const a=Array.from(fingers.values());
  zoomBy(d/drag.dist,(a[0][0]+a[1][0])/2,(a[0][1]+a[1][1])/2);drag.dist=d;
 }
});
function release(e){
 if(e.type==='pointerup'&&drag?.action==='swipe'&&e.pointerType!=='mouse'&&Math.abs(e.clientY-drag.y0)<54&&Math.abs(e.clientX-drag.x0)>62)move(e.clientX<drag.x0?1:-1);
 fingers.delete(e.pointerId);drag=null;frame.classList.remove('dragging');
}
frame.addEventListener('pointerup',release);
frame.addEventListener('pointercancel',release);
const isFull=()=>document.fullscreenElement===stage||stage.classList.contains('fullwindow');
function fullState(){
 $('full').innerHTML=icon(isFull()?'shrink':'full');
 document.body.classList.toggle('expanded',isFull());fitFrame();
}
async function exitFull(){
 if(document.fullscreenElement===stage)await document.exitFullscreen();
 stage.classList.remove('fullwindow');fullState();
}
async function toggleFull(){
 if(isFull())return exitFull();
 try{await stage.requestFullscreen();}catch(_){stage.classList.add('fullwindow');}
 fullState();
}
$('full').onclick=toggleFull;
document.addEventListener('fullscreenchange',fullState);
new ResizeObserver(fitFrame).observe(stage);
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&stage.classList.contains('fullwindow')){exitFull();return;}
 if(e.ctrlKey||e.metaKey||e.altKey||page!=='viewer'||e.defaultPrevented)return;
 if(e.target.matches('input,textarea,select'))return;
 switch(e.key){
 case 'ArrowLeft':move(-1);break;
 case 'ArrowRight':move(1);break;
 case 'f':case 'F':toggleFull();break;
 case '0':resetFit();break;
 case '=':case '+':zoomBy(1.5);break;
 case '-':zoomBy(1/1.5);break;
 case 'Escape':resetFit();break;
 default:return;
 }
 e.preventDefault();
});
let areaKey='',onlyCompare=false,lastGrid='';
function archive(part){
 document.title='全部机位 ｜ 东北大学浑南校区';
 const key=part[1]??'';
 if(key!==lastGrid){
  filter='';onlyCompare=false;$('query').value='';$('only').checked=false;gridScroll=0;
  gridMounted=false;
 }
 lastGrid=key;
 areaKey=key!==''&&areas[Number(key)]?areas[Number(key)]:'';
 if(!gridMounted){gridButtons();cards();gridMounted=true;}
 window.scrollTo(0,gridScroll);
}
function gridButtons(){
 $('places').innerHTML=['',...areas].map((area,i)=>`<button type="button" data-a="${i-1}" aria-pressed="${area===areaKey}">${safe(area||'全部地点')}</button>`).join('');
}
const alias={'宿舍区':'宿舍','宿舍楼':'宿舍','学生宿舍':'宿舍','李华天馆':'华天馆','计算机学院':'信息学馆','一教':'一号教学楼','1号教学楼':'一号教学楼','食堂楼':'生活服务中心','学生生活服务中心':'生活服务中心','学生活动中心':'学生中心','体育馆':'风雨操场','西看台':'田径场','建筑学馆':'江河建筑楼','建筑楼':'建筑楼','文官学馆':'文管学馆','1号实验楼':'综合实验楼','教学楼1':'一号教学楼','石桥':'石拱桥','校内道路':'校内道路'};
const normalize=s=>s.toLowerCase().replace(/[\s·　]/g,'');
function cards(){
 let word=normalize(filter);word=alias[word]?normalize(alias[word]):word;
 const number=/^#?\d+$/.test(word)?Number(word.replace('#','')):null;
 const results=photos.filter((q,i)=>{
  const s=captions[i];
  if((onlyCompare&&!q.compare)||(areaKey&&s.area!==areaKey))return false;
  if(number!==null)return q.id===number;
  return !word||normalize(s.area+s.head+q.title).includes(word);
 });
 $('count').textContent=`${results.length} / ${photos.length} 个机位`;
 $('cards').innerHTML=results.map(q=>`<a class="card" href="${onlyCompare?'#compare/':areaKey?'#area/':'#'}${q.id}" title="${safe(q.title)}">
 <span class="cardpic"><img src="${path(q,'thumbs')}" alt="" loading="lazy" decoding="async">${q.compare?icon('compare'):''}</span>
 <span class="cap"><b>${nn(q.id)}</b><span>${safe(q.title)}</span></span></a>`).join('')
 ||`<div class="empty"><p>未找到匹配的机位</p><button id="clear">清除筛选</button></div>`;
 if($('clear'))$('clear').onclick=()=>{$('query').value='';filter='';$('only').checked=false;onlyCompare=false;if(areaKey)location.hash='#grid';else cards();};
}
$('query').oninput=e=>{filter=e.target.value.trim();cards();};
$('only').onchange=e=>{onlyCompare=e.target.checked;cards();};
$('places').onclick=e=>{
 const el=e.target.closest('button');if(!el)return;
 const area=areas[Number(el.dataset.a)]||'';
 filter='';$('query').value='';areaKey=area;
 gridButtons();cards();
 lastGrid=area?el.dataset.a:'';
 const address=area?'#grid/'+el.dataset.a:'#grid';
 try{history.replaceState(null,'',address);}catch(_){if(location.hash!==address)location.hash=address;}
};
function highlight(id,state){
 $(`pin-${id}`).classList.toggle('mark',state);
 $(`place-${id}`).classList.toggle('mark',state);
}
function map(q){
 document.title='校园地图 ｜ 东北大学浑南校区';
 if(!mapReady){
  $('pins').innerHTML=atlas.pins.map(({title,id,p},k)=>`<a class="pin" id="pin-${id}" data-i="${id}"
   aria-label="${safe(title)}" style="left:${p[0]}%;top:${p[1]}%" href="#area/${id}">${nn(k+1,2)}<span>${safe(title)}</span></a>`).join('');
  $('placelist').innerHTML=atlas.pins.map(({title,id},k)=>`<a id="place-${id}" data-i="${id}" href="#area/${id}"><span class="pinid">${nn(k+1,2)}</span>${safe(title)}</a>`).join('');
  $('scale').style.width=(10000/atlas.width)+'%';
  for(const item of document.querySelectorAll('#map [data-i]')){
    for(const event of ['mouseenter','focus'])item.addEventListener(event,()=>highlight(item.dataset.i,true));
    for(const event of ['mouseleave','blur'])item.addEventListener(event,()=>highlight(item.dataset.i,false));
  }
  mapReady=true;
 }
 $('pins').querySelector('.camera')?.remove();
 const info=$('locate');
 const msg='图上为北。点选图中的编号或地点索引，进入对应地点的图集。';
 if(q&&q.xy.every(r=>r>=0&&r<=100)){
  const marker=document.createElement('div');
  marker.className='camera';marker.style.left=q.xy[0]+'%';marker.style.top=q.xy[1]+'%';
  marker.innerHTML=q.heading===null?'•':`<i style="transform:rotate(${q.heading}deg)">↑</i>`;
  $('pins').append(marker);
  const desc=q.heading===null?'垂直向下':`方位角 ${q.heading.toFixed(1)}°`;
  const home=priorHash.endsWith('/'+q.id)||priorHash==='#'+q.id?priorHash:'#'+q.id;
  info.innerHTML=`<img src="${path(q,'thumbs')}" alt=""><strong>机位 ${nn(q.id)} &nbsp;·&nbsp; ${safe(q.title)}</strong>
  绿色标记为相机位置，${desc}。<br>高度 ${q.z.toFixed(2)} 米，以模型原点为基准。
  <a href="${home}">返回此机位 ${icon('next')}</a><a href="#map">隐藏机位标记</a>`;
 }else info.innerHTML=`${msg}<br>正射范围为 ${atlas.width} × ${atlas.width} 米。图中建筑及道路均为 Blender 模型。`;
}
if('scrollRestoration' in history)history.scrollRestoration='manual';
if(atlas.draft)$('draft').textContent=' · 渲染中';
window.addEventListener('hashchange',navigate);
navigate();
})();
