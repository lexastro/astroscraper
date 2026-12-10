// The mining game inside the Rig hub's disc (concepts/rig-dial.html). Needs rig-hud/rh.js for the hub's chrome.
// The disc is the vein seen from above: reward spots (as in the Drain test) and red ground. One gold puck is both the
// needle and the steering weight. Strike to throw it (bearing, then depth), then hold it on a spot while the ground
// pushes it about; Stabilizers pin the hotspots that push.
(function(){
const TIER={raw:{n:'Raw',c:'#b3bcc6',r:0.2},clear:{n:'Clear',c:'#5ec8ff',r:0.165},pure:{n:'Pure',c:'#b48bff',r:0.13}};
const GOLD='#f2b63c',RIM=0.93,TAU=Math.PI*2;
const HINT={
 two:{aim1:'Strike (F) to stop the line on a bearing.',aim2:'Strike again (F) to drop the puck on a spot. Red ruptures the vein.'},
 hold:{aim1:'Press and hold F when the line points where you want…',aim2:'…and let go when the puck is on the spot.'},
 one:{aim1:'One strike (F): the puck rides the line in and out. Stop it on a spot.',aim2:''}};
function rng(seed){let s=seed>>>0;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}}
const tiles=new Image();let tilesOK=false;tiles.onload=()=>tilesOK=true;

function mount(el,o={}){
  o={variant:'two',base:'',seed:7,hub:true,auto:false,...o};tiles.src=tiles.src||(o.base+'../icons/gear-tiles.webp');
  const G={variant:o.variant,views:[],keys:{},target:null,seed:o.seed,stats:{}};
  el.innerHTML=`<div class="rdWrap"><div class="rdHub"></div><div class="rdSide"><div class="rdHint"></div><div class="rdBtns"></div><div class="rdYield"></div></div></div>`;
  const hubEl=el.querySelector('.rdHub'),hintEl=el.querySelector('.rdHint'),btnEl=el.querySelector('.rdBtns'),yEl=el.querySelector('.rdYield');
  const cv=document.createElement('canvas');cv.width=cv.height=560;cv.style.cssText='width:100%;height:100%;display:block;touch-action:none';G.views.push(cv);
  let hubKey='',hpEl=null;
  function chrome(){const k=G.stabs+'|'+(G.phase==='rupt');if(k===hubKey)return;hubKey=k;
    if(!o.hub){if(!cv.parentNode){hubEl.className='rdHub bare';hubEl.appendChild(cv)}return}
    hubEl.innerHTML=RH.hub({base:o.base,dial:{},stab:{t:String(G.stabs)},hp:1,heart:{fill:0.6,cls:'fill'},lance:{}});
    const d=hubEl.querySelector('.disc');d.innerHTML='';d.appendChild(cv);d.style.cursor='crosshair';hpEl=hubEl.querySelector('.hpN b');
    const sb=hubEl.querySelector('.sqAb[title^="Stabilizer"]');if(sb)sb.onclick=e=>{e.stopPropagation();pin()}}

  function newVein(){const R=rng(G.seed++);const rnd=(a,b)=>a+R()*(b-a);
    const spots=[];['raw','clear','pure','raw','clear','pure'].forEach((tier,i)=>{const r0=TIER[tier].r;
      for(let t=0;t<600;t++){const a=rnd(0,TAU),d=rnd(0.3,0.72),x=Math.cos(a)*d,y=Math.sin(a)*d;
        if(spots.some(s=>Math.hypot(x-s.x,y-s.y)<r0+s.r0+0.07))continue;
        spots.push({x,y,r0,r:r0,tier,gt:Math.floor(rnd(0,37)),known:tier==='raw',d:0});break}});
    const reds=[];spots.filter(s=>s.tier!=='raw').forEach(p=>{if(reds.length>=3)return;for(let t=0;t<300;t++){const a=rnd(0,TAU),rr=rnd(0.1,0.13),d=p.r0+rr+rnd(0.03,0.09),x=p.x+Math.cos(a)*d,y=p.y+Math.sin(a)*d;
        if(Math.hypot(x,y)>0.82||spots.some(s=>Math.hypot(x-s.x,y-s.y)<s.r0+rr+0.02)||reds.some(s=>Math.hypot(x-s.x,y-s.y)<s.r+rr))continue;reds.push({x,y,r:rr});break}});
    const a0=rnd(0,TAU);const hots=[0,1,2].map(i=>({a:a0+i*TAU/3+rnd(-0.4,0.4),s:rnd(0.5,0.9),f:rnd(0.5,1.1),ph:rnd(0,TAU),w:rnd(-0.12,0.12),pin:false}));
    Object.assign(G,{spots,reds,hots,phase:'aim1',t:0,ang:rnd(0,TAU),u:0,dir:1,k:1,pivot:{x:0,y:0},puck:{x:0,y:0,vx:0,vy:0},clock:0,clockMax:1,rupt:0,stabs:3,over:0,clean:null,cur:null,held:false,msg:'',flash:0})}
  const ray=()=>{const c=Math.cos(G.ang),s=Math.sin(G.ang),p=G.pivot,b=p.x*c+p.y*s,cc=p.x*p.x+p.y*p.y-RIM*RIM;return {c,s,L:-b+Math.sqrt(Math.max(0,b*b-cc))}};
  const at=u=>{const r=ray();return {x:G.pivot.x+r.c*r.L*u,y:G.pivot.y+r.s*r.L*u}};
  const spotAt=p=>G.spots.find(s=>s.d<1&&Math.hypot(p.x-s.x,p.y-s.y)<s.r);
  const inRed=p=>G.reds.some(s=>Math.hypot(p.x-s.x,p.y-s.y)<s.r);
  const uOne=t=>0.5-0.5*Math.cos(t*TAU/1.9);

  function land(){const p=at(G.u);G.puck={x:p.x,y:p.y,vx:0,vy:0};G.flash=1;
    if(inRed(p)){G.phase='rupt';G.msg='Struck red ground: the vein ruptured.';return}
    const s=spotAt(p);G.clean=s&&Math.hypot(p.x-s.x,p.y-s.y)<s.r*0.45?s:null;G.phase='drill';G.clockMax=G.clock=G.over?18:30;
    G.msg=s?(G.clean?'Clean strike on ':'On ')+TIER[s.tier].n+(G.clean?': it drains faster.':'.')+' Drag the puck to hold it there.':'Bare rock. Drag the puck onto a spot.'}
  function press(){const p=G.phase,v=G.variant;
    if(p==='aim1'){if(v==='one'){land()}else{G.phase='aim2';G.u=0;G.dir=1;G.held=v==='hold'}}
    else if(p==='aim2'&&v==='two')land();
    else if(p==='done')bank();else if(p==='rupt'||p==='banked')newVein()}
  function release(){if(G.phase==='aim2'&&G.variant==='hold'&&G.held){G.held=false;land()}}
  function bank(){G.phase='banked';G.msg='Banked.'}
  function overdrill(){if(G.phase!=='done')return;G.over++;G.pivot={x:G.puck.x,y:G.puck.y};G.phase='aim1';G.t=0;G.reds.forEach(r=>r.r*=1.22);G.msg=''}
  function pin(h){if(G.phase!=='drill'&&G.phase!=='aim1'&&G.phase!=='aim2')return;if(G.stabs<=0)return;
    h=h||G.hots.filter(x=>!x.pin).sort((a,b)=>b.s-a.s)[0];if(!h||h.pin)return;h.pin=true;G.stabs--;
    const q=G.spots.filter(s=>!s.known).sort((a,b)=>Math.hypot(a.x-G.puck.x,a.y-G.puck.y)-Math.hypot(b.x-G.puck.x,b.y-G.puck.y))[0];if(q)q.known=true}
  const hotPos=h=>({x:Math.cos(h.a)*0.84,y:Math.sin(h.a)*0.84});

  function step(dt){G.t+=dt;G.flash=Math.max(0,G.flash-dt*2.5);const P=G.puck;
    G.spots.forEach(s=>s.r=s.r0*G.k*(1-0.4*s.d));
    if(G.phase==='aim1'||G.phase==='aim2'){G.k=Math.max(0.6,G.k-0.022*dt);
      const w=2.3*(1+0.3*G.over);
      if(G.phase==='aim1'){G.ang+=w*dt;if(G.variant==='one')G.u=uOne(G.t)}
      else{G.u+=G.dir*1.2*dt;if(G.u>=1){G.u=1;G.dir=-1}if(G.u<=0){G.u=0;G.dir=1}}
      if(o.auto)autoAim()}
    else if(G.phase==='drill'){let fx=0,fy=0;const ramp=0.55+0.7*(1-G.clock/G.clockMax)+0.3*G.over;
      G.hots.forEach(h=>{if(h.pin)return;h.a+=h.w*dt;const q=hotPos(h),dx=P.x-q.x,dy=P.y-q.y,d=Math.hypot(dx,dy)||1,f=h.s*(0.55+0.45*Math.sin(G.t*h.f+h.ph));fx+=dx/d*f;fy+=dy/d*f});
      fx=fx*ramp*0.55+Math.sin(G.t*2.3)*0.05;fy=fy*ramp*0.55+Math.cos(G.t*1.7)*0.05;
      let sx=0,sy=0;if(G.target){const dx=G.target.x-P.x,dy=G.target.y-P.y,d=Math.hypot(dx,dy)||1,m=Math.min(1,d*5)*1.5;sx=dx/d*m;sy=dy/d*m}
      const K=G.keys;sx+=((K.d||K.arrowright?1:0)-(K.a||K.arrowleft?1:0))*1.5;sy+=((K.s||K.arrowdown?1:0)-(K.w||K.arrowup?1:0))*1.5;
      if(o.auto){const s=autoSpot();if(s){const dx=s.x-P.x,dy=s.y-P.y,d=Math.hypot(dx,dy)||1,m=Math.min(1,d*5)*1.35;sx=dx/d*m;sy=dy/d*m}}
      P.vx+=(fx+sx)*dt;P.vy+=(fy+sy)*dt;const dm=Math.exp(-3*dt);P.vx*=dm;P.vy*=dm;P.x+=P.vx*dt;P.y+=P.vy*dt;
      const pr=Math.hypot(P.x,P.y);if(pr>RIM-0.05){P.x*=(RIM-0.05)/pr;P.y*=(RIM-0.05)/pr;const nx=P.x/pr,ny=P.y/pr,vn=P.vx*nx+P.vy*ny;if(vn>0){P.vx-=vn*nx;P.vy-=vn*ny}}
      const s=spotAt(P);G.cur=s||null;if(s){s.d=Math.min(1,s.d+dt/8*(s===G.clean?1.3:1));s.known=true}
      G.reds.forEach(r=>r.r+=0.0035*dt*(1+G.over));
      G.rupt=Math.max(0,Math.min(1,G.rupt+(inRed(P)?dt/1.5:-dt/3)));
      G.clock-=dt;G.msg=G.t>3?'':G.msg;
      if(G.rupt>=1){G.phase='rupt';G.msg='Held in the red too long: the vein ruptured.'}
      else if(G.clock<=0){G.clock=0;G.phase='done';G.msg=''}
      if(o.auto&&G.stabs>0&&Math.random()<dt*0.25)pin()}
    else if(o.auto&&(G.phase==='done'||G.phase==='banked'||G.phase==='rupt')){G.idle=(G.idle||0)+dt;if(G.idle>2.2){G.idle=0;if(G.phase==='done'&&G.over<1)overdrill();else press()}}}
  // a demo player for the unattended views: aims at the best spot it can reach
  function autoSpot(){return G.cur&&G.cur.d<1?G.cur:G.spots.filter(s=>s.d<1).sort((a,b)=>Math.hypot(a.x-G.puck.x,a.y-G.puck.y)-Math.hypot(b.x-G.puck.x,b.y-G.puck.y))[0]}
  function autoAim(){if(G.t<1.2)return;const hit=p=>!inRed(p)&&G.spots.some(s=>s.d<1&&s.tier!=='raw'&&Math.hypot(p.x-s.x,p.y-s.y)<s.r*0.6);
    if(G.phase==='aim1'){if(G.variant==='one'){if(hit(at(G.u)))press()}else{for(let u=0.15;u<1;u+=0.05)if(hit(at(u))){press();break}}}
    else if(hit(at(G.u))){if(G.variant==='hold')release();else press()}}

  function draw(c){const W=c.width,x=c.getContext('2d'),R=W/2,px=v=>R+v*R,sc=v=>v*R;x.clearRect(0,0,W,W);x.save();x.beginPath();x.arc(R,R,R,0,TAU);x.clip();
    x.fillStyle='#0b0f14';x.fillRect(0,0,W,W);x.strokeStyle='#1d252e';x.lineWidth=W/280;[0.33,0.66,RIM].forEach(r=>{x.beginPath();x.arc(R,R,sc(r),0,TAU);x.stroke()});
    x.beginPath();x.moveTo(R,0);x.lineTo(R,W);x.moveTo(0,R);x.lineTo(W,R);x.stroke();
    G.reds.forEach(r=>{x.beginPath();x.arc(px(r.x),px(r.y),sc(r.r),0,TAU);x.fillStyle='rgba(200,48,36,.5)';x.fill();x.strokeStyle='#ff5c4d';x.lineWidth=W/200;x.stroke()});
    G.spots.forEach(s=>{const C=TIER[s.tier].c,cx=px(s.x),cy=px(s.y),r=sc(s.r);x.globalAlpha=s.d>=1?0.3:1;
      x.beginPath();x.arc(cx,cy,r,0,TAU);x.fillStyle=C+'38';x.fill();x.strokeStyle=C;x.lineWidth=W/170;x.stroke();
      if(s.d>0){x.beginPath();x.moveTo(cx,cy);x.arc(cx,cy,r,-Math.PI/2,-Math.PI/2+TAU*s.d);x.closePath();x.fillStyle=C+'8c';x.fill()}
      const g=r*1.25;if(s.known&&tilesOK){const tw=tiles.width/8,th=tiles.height/5;x.save();x.beginPath();x.arc(cx,cy,r*0.86,0,TAU);x.clip();x.drawImage(tiles,(s.gt%8)*tw,Math.floor(s.gt/8)*th,tw,th,cx-g/2,cy-g/2,g,g);x.restore()}
      else if(!s.known){x.fillStyle=C;x.font=`700 ${r*1.1}px ui-monospace,Consolas,monospace`;x.textAlign='center';x.textBaseline='middle';x.fillText('?',cx,cy+r*0.06)}
      x.globalAlpha=1});
    // the Stabilizer hotspots, as on today's steering pad: three labelled dots with the triangle drawn between them
    {const H=G.hots.map(hotPos);x.strokeStyle='#3d5266';x.lineWidth=W/260;x.beginPath();H.forEach((q,i)=>i?x.lineTo(px(q.x),px(q.y)):x.moveTo(px(q.x),px(q.y)));x.closePath();x.stroke();
     G.hots.forEach((h,i)=>{const q=H[i],cx=px(q.x),cy=px(q.y),r=sc(0.062),pu=G.phase==='drill'&&!h.pin?0.55+0.45*Math.sin(G.t*h.f+h.ph):0;
      x.beginPath();x.arc(cx,cy,r*(1+0.25*pu),0,TAU);x.fillStyle=h.pin?'#7fd88a':'#141a21';x.fill();x.strokeStyle=h.pin?'#c9f5cf':GOLD;x.lineWidth=W/220;x.stroke();
      x.fillStyle=h.pin?'#7fd88a':'#cfd8e0';x.font=`700 ${sc(0.095)}px ui-monospace,Consolas,monospace`;x.textAlign='center';x.textBaseline='middle';x.fillText('S'+(i+1),px(q.x*0.78),px(q.y*0.78))})}
    const P=G.puck,pr=sc(0.075);
    if(G.phase==='aim1'||G.phase==='aim2'){const r=ray(),p0=G.pivot,e=at(1);
      for(let i=1;i<=6&&G.phase==='aim1';i++){const a=G.ang-i*0.07;x.strokeStyle=`rgba(242,182,60,${0.16-i*0.024})`;x.lineWidth=W/110;x.beginPath();x.moveTo(px(p0.x),px(p0.y));x.lineTo(px(p0.x+Math.cos(a)*r.L),px(p0.y+Math.sin(a)*r.L));x.stroke()}
      if(G.variant==='one'&&G.phase==='aim1'){x.strokeStyle='rgba(242,182,60,.35)';x.lineWidth=W/240;x.setLineDash([W/90,W/90]);x.beginPath();const a0=G.ang,t0=G.t;for(let i=0;i<=16;i++){const tt=i*0.045;G.ang=a0+2.3*(1+0.3*G.over)*tt;const q=at(uOne(t0+tt));i?x.lineTo(px(q.x),px(q.y)):x.moveTo(px(q.x),px(q.y))}G.ang=a0;x.stroke();x.setLineDash([])}
      x.strokeStyle=GOLD;x.lineWidth=W/150;x.beginPath();x.moveTo(px(p0.x),px(p0.y));x.lineTo(px(e.x),px(e.y));x.stroke();
      x.fillStyle=GOLD;x.beginPath();x.arc(px(p0.x),px(p0.y),W/110,0,TAU);x.fill();
      if(G.phase==='aim2'||G.variant==='one'){const q=at(G.u);puck(x,px(q.x),px(q.y),pr,W,null)}}
    else{x.strokeStyle='rgba(242,182,60,.55)';x.lineWidth=W/190;x.beginPath();x.moveTo(R,R);x.lineTo(px(P.x),px(P.y));x.stroke();
      if(G.target&&G.phase==='drill'){x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=W/260;x.setLineDash([W/100,W/100]);x.beginPath();x.moveTo(px(P.x),px(P.y));x.lineTo(px(G.target.x),px(G.target.y));x.stroke();x.setLineDash([])}
      puck(x,px(P.x),px(P.y),pr,W,G.cur&&TIER[G.cur.tier].c)}
    if(G.flash>0){x.strokeStyle=`rgba(255,243,208,${G.flash})`;x.lineWidth=W/120;x.beginPath();x.arc(px(P.x),px(P.y),pr+sc(0.3)*(1-G.flash),0,TAU);x.stroke()}
    if(G.rupt>0||G.phase==='rupt'){x.fillStyle=`rgba(255,60,40,${G.phase==='rupt'?0.35:G.rupt*(0.25+0.15*Math.sin(G.t*14))})`;x.fillRect(0,0,W,W)}
    if(G.phase==='drill'||G.phase==='done'){x.strokeStyle='#26303a';x.lineWidth=W/50;x.beginPath();x.arc(R,R,R-W/100,0,TAU);x.stroke();x.strokeStyle=GOLD;x.beginPath();x.arc(R,R,R-W/100,Math.PI*0.75,Math.PI*0.75+TAU*(1-G.clock/G.clockMax));x.stroke()}
    x.restore()}
  function puck(x,cx,cy,r,W,glow){if(glow){x.strokeStyle=glow;x.lineWidth=W/90;x.beginPath();x.arc(cx,cy,r*1.55,0,TAU);x.stroke()}
    x.fillStyle=GOLD;x.strokeStyle='#fff3d0';x.lineWidth=W/170;x.beginPath();x.arc(cx,cy,r,0,TAU);x.fill();x.stroke();x.fillStyle='#0b0f14';x.beginPath();x.arc(cx,cy,r*0.28,0,TAU);x.fill()}

  const yields=()=>G.spots.filter(s=>s.d>0.08).map(s=>`<span style="color:${TIER[s.tier].c}">${TIER[s.tier].n} · ${Math.round(s.d*100)}%</span>`).join('  ')||'<span style="color:#5d6b78">nothing yet</span>';
  function ui(){chrome();const p=G.phase,H=HINT[G.variant];
    const hint=G.msg||(p==='aim1'||p==='aim2'?(G.over?'Overdrill: the line turns on the puck now. ':'')+H[p]:p==='drill'?(G.rupt>0.05?'In the red! Pull it out.':G.hots.every(h=>h.pin)?'All hotspots pinned: the puck holds steady.':G.stabs>0?'The ground pushes the puck. Drag it; pin a hotspot with a Stabilizer (E, or click one).':'Hold it on the spot.'):p==='done'?'The vein is spent.':p==='rupt'?'':'');
    if(hintEl.textContent!==hint)hintEl.textContent=hint;
    const b=p==='done'?'<button data-a="bank">Bank it <kbd>F</kbd></button><button class="alt" data-a="over">Overdrill <kbd>O</kbd></button>':p==='rupt'||p==='banked'?'<button data-a="new">Next vein <kbd>F</kbd></button>':p==='drill'?'':`<button data-a="strike">Strike <kbd>F</kbd></button>`;
    if(btnEl.dataset.k!==b){btnEl.dataset.k=b;btnEl.innerHTML=b}
    const y=p==='aim1'||p==='aim2'?`<span style="color:#9fb3c6">spots ${Math.round(G.k*100)}% wide</span>`:yields();if(yEl.dataset.k!==y){yEl.dataset.k=y;yEl.innerHTML=y}
    if(hpEl){const cur=G.cur,t=p==='drill'?(cur?TIER[cur.tier].n.toUpperCase()+' '+Math.round(cur.d*100)+'%':'BARE ROCK'):p==='aim1'?(G.variant==='hold'?'HOLD F':'STRIKE F'):p==='aim2'?(G.variant==='hold'?'LET GO':'STRIKE F'):p==='done'?'F BANK · O OVERDRILL':p==='rupt'?'RUPTURED · F':'BANKED · F';if(hpEl.textContent!==t){hpEl.textContent=t;hpEl.style.color=p==='drill'&&cur?TIER[cur.tier].c:p==='rupt'?'#ff5c4d':'#f2b63c'}}}

  // input
  const pos=e=>{const r=cv.getBoundingClientRect();return {x:((e.clientX-r.left)/r.width*2-1),y:((e.clientY-r.top)/r.height*2-1)}};
  cv.addEventListener('pointerdown',e=>{e.preventDefault();G.active=true;cv.setPointerCapture(e.pointerId);const p=pos(e);
    if(G.phase==='drill'){const h=G.hots.find(h=>!h.pin&&Math.hypot(hotPos(h).x-p.x,hotPos(h).y-p.y)<0.14);if(h)pin(h);else G.target=p}else press()});
  cv.addEventListener('pointermove',e=>{if(G.target)G.target=pos(e)});
  const up=()=>{G.target=null;release()};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
  btnEl.addEventListener('pointerdown',e=>{const a=e.target.closest('button');if(!a)return;G.active=true;a.dataset.a==='over'?overdrill():press()});
  btnEl.addEventListener('pointerup',release);
  el.addEventListener('pointerdown',()=>{document.querySelectorAll('.rdWrap').forEach(w=>w.classList.remove('on'));el.querySelector('.rdWrap').classList.add('on');mount.active=G});
  if(!mount.keys){mount.keys=true;
    addEventListener('keydown',e=>{const g=mount.active;if(!g||e.repeat&&(e.key==='f'||e.key===' '))return;const k=e.key.toLowerCase();g.keys[k]=true;
      if(k==='f'||k===' '){e.preventDefault();g.press()}else if(k==='o')g.overdrill();else if(k==='e')g.pin();else if(k==='r')g.newVein();else if(k.startsWith('arrow'))e.preventDefault()});
    addEventListener('keyup',e=>{const g=mount.active;if(!g)return;const k=e.key.toLowerCase();g.keys[k]=false;if(k==='f'||k===' ')g.release()})}
  Object.assign(G,{press,release,overdrill,pin,newVein,step,draw,setVariant(v){G.variant=v;newVein()}});
  newVein();let last=performance.now();
  (function loop(now){const dt=Math.min(0.05,(now-last)/1000);last=now;step(dt);G.views.forEach(draw);ui();requestAnimationFrame(loop)})(last);
  if(!mount.active&&!o.auto)mount.active=G;
  return G}

const CSS=`
.rdWrap{display:flex;align-items:flex-end;gap:14px;font-family:var(--mono)}
.rdHub{flex:none}.rdHub.bare{width:84px;height:84px;border-radius:50%;overflow:hidden;border:1.5px solid #2c3742;box-sizing:border-box}
.rdHub .rhHub.steer{margin-left:0}
.rdHub .rhHub .disc.dial{border-color:#2c3742;box-shadow:none}
.rdHub .rhHub .hpN{font-size:7px;letter-spacing:.06em}
.rdSide{display:flex;flex-direction:column;gap:5px;align-items:flex-start;min-width:0;padding-bottom:4px}
.rdHint{font-size:10px;line-height:1.35;color:#cfd8e0;max-width:210px;min-height:27px}
.rdBtns{display:flex;gap:5px;min-height:22px}
.rdBtns button{font:700 10.5px var(--mono);padding:4px 8px;border-radius:4px;border:1px solid #f2b63c;background:#f2b63c;color:#141a21;cursor:pointer}
.rdBtns button.alt{background:#141a21;color:#f2b63c}
.rdBtns kbd{font:inherit;font-size:9px;border:1px solid currentColor;border-radius:3px;padding:0 3px;margin-left:3px;opacity:.75}
.rdYield{font-size:9px;font-weight:700;letter-spacing:.06em;white-space:pre-wrap;min-height:12px}
`;
window.RD={mount,CSS,TIER};
})();
