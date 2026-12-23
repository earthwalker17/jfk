import * as T from "three";
import {OrbitControls} from "three/examples/jsm/controls/OrbitControls.js";
import {GLTFLoader} from "three/examples/jsm/loaders/GLTFLoader.js";
const $=id=>document.getElementById(id),ref=$('stage'),hint=$('hint'),t=(x,y,z)=>new T.Vector3(x,z,-y),data=@@CHECKS@@;
const shots=[
 ['Overview',[-169,-188,167],[5,-17,6],38,'From the railway toward Houston Street. Units are metres. Surrounding buildings and bystanders are approximate.'],
 ['Plan',[6,-20.005,349],[6,-20,0],29,'Up follows Houston Street toward the Depository. True north is about 15° clockwise from up. The plan combines sources from different dates.'],
 ['Elm Street',[-109,-94,78],[10,14,15],39,'The grassy knoll is on the left. The rail line, fence and pergola provide context. The available images do not establish a shooter by the fence.'],
 ['Motorcade',[-11.3,-4.6,2.8],[1.5,.58,1.33],38,'The dark blue Lincoln leads this group. Four escort motorcycles and a follow-up car are shown. Distances and trailing vehicles are illustrative.'],
 ['Interior',[-1.4,3.52,2.28],[.03,.06,.99],53,'A static scale figure occupies the right rear seat. Posture approximates Z312. Head, clothing and seat details cannot establish a wound path.'],
 ['Camera',data.camera_m,[-.54,-.7,.77],95,'View about 1.52 m above the pedestal with a 10.7° downward tilt. This digital camera omits the original lens distortion and shutter response.'],
 ['Depository',[41.8,-21,18.5],[41.8,55,18.5],46,'Seven rows of windows on the south face. The sixth floor at far right is the historical reference. Architectural details are approximate.'],
 ['Uncertainty',[49.1,3,25],[49.1,55,25],40,'The orange and yellow markers differ in height by about 3.8 m. The sources use different reference points. This gap cannot identify another window.']
];
const common=[['Book Depository',41,55,34],['Dal-Tex Building',101,64,34],['Records Building',99,12,32],['Criminal Courts',96,-19,37],['Old Red Courthouse',96,-73,32],['Triple Underpass',-69,-40,4],['Grassy knoll',-17,19,8],['Limousine',0,0,2.2],['Main Street',6,-39,0],['Commerce Street',-5,-76,1],['Elm Street',20,20,3.2]];
const compare=[['Reenactment reference',...data.ref,'m'],['Shared origin',...data.common,'y'],['Reported centre',...data.published,'o']];
let i=0,cam,renderer,controls,world,layer,model,markers=[],root,dir;
const basic=(color,opacity=1)=>new T.MeshBasicMaterial({color,transparent:opacity<1,opacity,depthTest:false,depthWrite:false});
function draw(){
 if(!renderer||!cam||!model)return;
 renderer.render(world,cam);
 const {clientWidth:w,clientHeight:h}=ref,occupied=[];
 for(const m of markers){
  const v=m.pos.clone().project(cam),x=(v.x+1)*w*.5,y=(1-v.y)*h*.5;
  const b=m.el;let left=x,top=y;
  const dx=b.offsetWidth*.5||43;
  let vis=(v.z<1&&v.z>-1&&x>dx+8&&x<w-dx-9&&y>35&&y<h-15);
  if(m.mode=='m')top+=45;
  if(m.mode=='y')top-=6;
  if(vis&&w<700&&top>h-96)vis=false;
  if(vis)for(const p of occupied)if(Math.abs(left-p.x)<dx+p.w+5&&Math.abs(top-p.y)<35){vis=false;break}
  if(vis)occupied.push({x:left,y:top,w:dx});
  b.style.left=left+'px';b.style.top=top+'px';b.style.visibility=vis?'visible':'hidden';
 }
}
function zoom(u){
 const ray=cam.position.clone().sub(controls.target);
 const n=Math.min(605,Math.max(.5,ray.length()*u));
 cam.position.copy(controls.target).add(ray.normalize().multiplyScalar(n));controls.update();draw()
}
function sync(){
 if(!model)return;
 const cmp=$('compare').checked;
 layer.visible=cmp;$('key').hidden=!cmp;
 for(let m of model.children){
  if(m.name.startsWith('Plaza_live'))m.visible=$('trees').checked;
  if(m.name.startsWith('Approximate_spectator')||m.name.startsWith('Observers_on'))m.visible=$('extras').checked&&! (i===5);
 }
 $('dots').replaceChildren();markers=[];
 let M=i===7?compare:i===6?[['Sixth floor SE',...data.ref]]:i<3?common:[];
 if(i===2)M=[common[0],common[7],['Camera position',...data.camera_m],['Fence',-26,8,5.2],common[10]];
 if($('labels').checked)for(let [name,x,y,z,mode] of M){
  let el=document.createElement('div');el.className='tag '+(mode||'');el.textContent=name;$('dots').append(el);
  markers.push({pos:t(x,y,z),el,mode})
 }
 size()
}
function size(){
 if(!renderer||!cam)return;
 const w=ref.clientWidth,h=ref.clientHeight;cam.aspect=w/h;
 const v=Math.max(1/cam.aspect,1/1.98);
 cam.fov=Math.min(103,2*Math.atan(18*v/shots[i][3])*180/Math.PI);
 cam.updateProjectionMatrix();renderer.setSize(w,h,false);draw();
}
function go(n){
 if(!model)return;
 i=n;let [s,p,q,f,desc]=shots[i];
 for(let [j,btn] of Array.from($('views').children).entries())btn.classList.toggle('on',j===n);
 $('title').textContent=s;$('detail').textContent=desc;
 if(n===7)$('compare').checked=true;
 else if(n===3||n===4||n===5)$('compare').checked=false;
 cam.position.copy(t(...p));cam.near=(i===5?.86:(i===4?.06:.17));controls.target.copy(t(...q));
 controls.minDistance=.55;controls.maxDistance=605;
 controls.update();
 const detail=[3,4,5].includes(i);
 const r=detail?22:137,ctr=detail?t(0,0,0):t(4,-17,0);
 dir.target.position.copy(ctr);dir.position.copy(ctr).add(new T.Vector3(-72,165,206));
 Object.assign(dir.shadow.camera,{left:-r,right:r,bottom:-r,top:r});
 dir.shadow.camera.updateProjectionMatrix();dir.shadow.normalBias=detail?.005:.06;
 dir.shadow.needsUpdate=true;
 sync()
}
function bind(){
 shots.forEach(([name],n)=>{const b=document.createElement('button');b.textContent=name;b.onclick=()=>go(n);$('views').append(b)});
 $('plus').onclick=()=>zoom(.74);$('minus').onclick=()=>zoom(1.35);$('reset').onclick=()=>go(i);
 for(let k of ['labels','trees','extras','compare'])$(k).onchange=()=>{dir.shadow.needsUpdate=true;sync()};
 $('clean').onclick=()=>{let on=document.querySelector('main').classList.toggle('clean');$('clean').textContent=on?'Show controls':'Clean view'};
 $('save').onclick=()=>{
  let a=document.createElement('a');a.download='Plaza-'+(i+1)+'.png';
  let color=world.background;world.background=new T.Color(0xdce3df);draw();a.href=renderer.domElement.toDataURL('image/png');a.click();world.background=color;draw();
 };
 new ResizeObserver(size).observe(ref);
}
async function start(){
 const bytes=Uint8Array.from(atob($('payload').textContent),c=>c.charCodeAt(0));$('payload').remove();
 const buffer=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
 const data3d=await new GLTFLoader().parseAsync(buffer,'');
 renderer=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});
 renderer.setPixelRatio(Math.min(1.6,devicePixelRatio));renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;
 renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.07;
 renderer.domElement.setAttribute('aria-label','Rotatable 3D model of Dealey Plaza');ref.prepend(renderer.domElement);$('backdrop').hidden=true;
 world=new T.Scene();model=data3d.scene;
 model.traverse(m=>{if(m.isMesh){m.receiveShadow=true;m.castShadow=!m.material.transparent;m.material.side=T.DoubleSide;if(m.material.metalness>.25)m.material.metalness*=.55}});
 world.add(model);
 world.add(new T.HemisphereLight(0xddeaff,0xb7a287,1.81));
 dir=new T.DirectionalLight(0xffeed1,2.45);world.add(dir,dir.target);
 dir.castShadow=true;dir.shadow.mapSize.set(2048,2048);dir.shadow.camera.near=3;dir.shadow.camera.far=510;dir.shadow.bias=-.000065;
 dir.shadow.autoUpdate=false;
 cam=new T.PerspectiveCamera(40,1,.1,1300);controls=new OrbitControls(cam,renderer.domElement);
 controls.maxPolarAngle=Math.PI*.497;controls.enableDamping=false;controls.addEventListener('change',draw);
 layer=new T.Group();world.add(layer);
 for(let [idx,item] of [data.ref,data.common,data.published].entries()){
  const col=[0x19ece3,0xffdc37,0xff8b37][idx],p=t(...item),o=t(0,0,1.2192);
  const dot=new T.Mesh(new T.SphereGeometry(.25,20,12),basic(col));dot.position.copy(p);dot.renderOrder=202;layer.add(dot);
  if(idx!==2){
   const path=new T.LineCurve3(o,p);
   const line=new T.Mesh(new T.TubeGeometry(path,1,.046,8,false),basic(col,.9));line.renderOrder=200;layer.add(line)
  }else{
   const ring=new T.Mesh(new T.TorusGeometry(data.published_radius_m,.065,8,140),basic(col));ring.renderOrder=201;ring.position.copy(p);layer.add(ring)
  }
 }
 bind();go(0);hint.hidden=true;
}
start().catch(e=>{hint.textContent='WebGL failed. The Blender file is available in the repository under models/.';console.error(e)});
