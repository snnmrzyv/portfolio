'use strict';
const root = document.documentElement;
const get = s=>document.querySelector(s);
const all = s=>[...document.querySelectorAll(s)];
const navigation=get('nav'), burger=get('.hamburger'), theme=get('.theme');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const readPref=k=>{try{return localStorage.getItem(k)}catch{return null}};
function remember(k,value){try{localStorage.setItem(k,value)}catch{}}
function setTheme(){
  const dark=root.dataset.theme==='dark';
  const label=dark ? theme.dataset.light : theme.dataset.dark;
  theme.setAttribute('aria-label',label);
  theme.title=label;
  get('meta[name=theme-color]').content=dark?'#0b0d10':'#f8fafc';
}
setTheme();
theme.addEventListener('click',()=>{
  root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';
  remember('theme',root.dataset.theme); setTheme(); draw();
});
function menu(open){
  navigation.classList.toggle('open',open);
  burger.setAttribute('aria-expanded',String(open));
}
burger.addEventListener('click',()=>menu(!navigation.classList.contains('open')));
document.addEventListener('click',e=>{if(!burger.contains(e.target))menu(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&navigation.classList.contains('open')){menu(false);burger.focus()}});
navigation.addEventListener('focusout',e=>{if(e.relatedTarget&&!navigation.contains(e.relatedTarget)&&e.relatedTarget!==burger)menu(false)});
const navLinks=all('nav a');
const chapters=navLinks.map(a=>get(a.hash));
function updateActive(){
  let active=-1;
  chapters.forEach((s,i)=>{if(!s.hidden&&s.getBoundingClientRect().top<=Math.max(120,innerHeight*.46))active=i});
  if(scrollY+innerHeight>=root.scrollHeight-3)active=chapters.length-1;
  navLinks.forEach((link,i)=>{
    if(i===active)link.setAttribute('aria-current','location');
    else link.removeAttribute('aria-current');
  });
}
let waiting=false;
addEventListener('scroll',()=>{if(!waiting){waiting=true;requestAnimationFrame(()=>{updateActive();waiting=false})}},{passive:true});
updateActive();
const reveal=new IntersectionObserver(changes=>changes.forEach(e=>{
  if(e.isIntersecting){ if(e.boundingClientRect.top>innerHeight*.66) e.target.classList.add('shown'); reveal.unobserve(e.target)}
}),{rootMargin:'0px 0px 3% 0px'});
all('.reveal').forEach(el=>reveal.observe(el));
function selectGroup(btn){
  const group=btn.parentElement;
  group.querySelectorAll('button').forEach(b=>{
    b.setAttribute('aria-pressed',String(b===btn));
    document.getElementById(b.getAttribute('aria-controls')).hidden=b!==btn;
  });
}
all('.switches button').forEach(btn=>btn.addEventListener('click',()=>{
  selectGroup(btn);
  const section=btn.closest('section');
  // Keep the whole group in view when the previous list was a different height.
  if (section.getBoundingClientRect().top>innerHeight*.32 || btn.getBoundingClientRect().top<90) {
    section.scrollIntoView({behavior:'instant'});
  }
  history.replaceState({}, '', '#'+btn.getAttribute('aria-controls'));
  updateActive();
}));

// The projection of each cross-section stays an ellipse. Compute its two
// projected axes directly and draw at a constant screen-space line width.
const canvas=get('canvas'), ctx=canvas.getContext('2d'), motion=get('.motion');
let playing=readPref('motion')!=='off'&&!reduced.matches;
let visible=false,frame=0,last=0,phase=0,px=0,py=0,mx=0,my=0;
const TAU=2*Math.PI, cos=Math.cos,sin=Math.sin;
function draw(){
  const w=canvas.width;
  if(!w)return;
  const n=172, dark=root.dataset.theme==='dark';
  const tilt=.827+sin(phase*.87)*.07+py*.06;
  const turn=-.685+.115*sin(phase*.7)+px*.1;
  const offset=1.53+.25*sin(phase*.8);
  const st=sin(tilt),ct=cos(tilt),s=sin(turn),c=cos(turn);
  const ellipses=[];
  let left=9,right=-9,top=9,bottom=-9;
  for(let i=0;i<n;i++){
    const u=i*TAU/n,p=.5*u+offset;
    const vx=cos(u)*c-sin(u)*ct*s,vy=cos(u)*s+sin(u)*ct*c;
    const lift=-.55*sin(2*u+.3)*st;
    const x=1.28*vx-s*lift,y=1.28*vy+c*lift;
    const ax=1.15*(sin(p)*vx-cos(p)*st*s),ay=1.15*(sin(p)*vy+cos(p)*st*c);
    const bx=.6*(cos(p)*vx+sin(p)*st*s),by=.6*(cos(p)*vy-sin(p)*st*c);
    const ex=Math.hypot(ax,bx),ey=Math.hypot(ay,by);
    left=Math.min(left,x-ex);right=Math.max(right,x+ex);
    top=Math.min(top,y-ey);bottom=Math.max(bottom,y+ey);
    ellipses.push([ax,ay,bx,by,x,y]);
  }
  ctx.resetTransform();ctx.clearRect(0,0,w,w);
  const scale=.912*w/Math.max(right-left,bottom-top);
  const dx=w/2-scale*(left+right)/2,dy=w/2-scale*(top+bottom)/2;
  ctx.fillStyle=dark?'rgba(11,13,16,.024)':'rgba(248,250,252,.025)';
  ctx.lineWidth=w/493;
  ellipses.forEach(([ax,ay,bx,by,x,y],i)=>{
    ctx.setTransform(ax*scale,ay*scale,bx*scale,by*scale,dx+x*scale,dy+y*scale);
    ctx.beginPath();ctx.arc(0,0,1,0,TAU);ctx.closePath();ctx.resetTransform();
    ctx.fill();
    const accent=i>137&&i<146;
    ctx.strokeStyle=accent?(dark?'#6798ff':'#1557ff'):(dark?'#e7edf5':'#0b0d10');
    ctx.stroke();
  });
}
function animate(now){
  if(!playing||!visible||document.hidden){frame=0;last=0;return}
  if(now-last>40){
    phase+=Math.min(now-last,80)*.00032;
    px+=(mx-px)*.105;py+=(my-py)*.105;
    last=now;draw();
  }
  frame=requestAnimationFrame(animate);
}
function sync(){
  motion.classList.toggle('stopped',!playing);
  motion.title=playing?motion.dataset.pause:motion.dataset.play;
  motion.setAttribute('aria-label',motion.title);
  if(!frame&&playing&&visible&&!document.hidden)frame=requestAnimationFrame(animate);
}
motion.addEventListener('click',()=>{playing=!playing;remember('motion',playing?'on':'off');sync()});
canvas.addEventListener('pointermove',e=>{if(e.pointerType==='mouse'){mx=e.offsetX/canvas.clientWidth-.5;my=e.offsetY/canvas.clientHeight-.5}});
canvas.addEventListener('pointerleave',()=>{mx=0;my=0});
new IntersectionObserver(([e])=>{visible=e.isIntersecting;sync()}).observe(canvas);
document.addEventListener('visibilitychange',sync);
reduced.addEventListener('change',()=>{playing=!reduced.matches&&readPref('motion')!=='off';sync()});
function resize(){
  const size=Math.min(1500,Math.ceil(canvas.getBoundingClientRect().width*Math.max(2,devicePixelRatio)));
  if(canvas.width!==size)canvas.width=canvas.height=size;
  draw();
}
new ResizeObserver(resize).observe(canvas);
resize();sync();
