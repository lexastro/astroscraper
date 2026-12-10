// The "zoomed strike" dial (concepts/rig-zoom.html): today's drill on the Rig hub's disc. Needs rig-hud/rh.js and rd.js
// (for its CSS and tiers). Strike as on the dial (hold F, let go), then the vein zooms in on where the needle landed,
// the way the drill meter zooms on the struck band. Only the vein zooms, and once zoomed the ground stays put. The
// gold needle then behaves as the meter's needle does in the game (same constants), in two directions: it sways about
// a resting point, and the white puck is that resting point. Drag the white puck inside its reach, the shape between
// the middle of the disc and the pinned Stabilizers, and the needle comes round to it over a couple of seconds.
// The yield is the grade the needle spent the most time on, as today.
(function(){
const TIER=RD.TIER,GOLD='#f2b63c',RIM=0.93,TAU=Math.PI*2,ZOOM=3,DOT=0.14,OUT=0.84,K_BASE=1,K_STAB=3.5,STAB_CALM=0.5,SWAY_T=0.6,STEER_LAG=2.5,STEER_WOBBLE=0.4,TURB={raw:0.17,clear:0.22,pure:0.25};
const gauss=()=>Math.sqrt(-2*Math.log(1-Math.random()))*Math.cos(TAU*Math.random());
function rng(seed){let s=seed>>>0;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}}
const tiles=new Image();let tilesOK=false;tiles.onload=()=>tilesOK=true;
function mount(el,o={}){
  o={base:'',seed:7,hub:true,auto:false,pins:null,spread:null,...o};tiles.src=tiles.src||(o.base+'../icons/gear-tiles.webp');
  const G={views:[],keys:{},target:null,seed:o.seed};
  el.innerHTML=`<div class="rdWrap"><div class="rdHub"></div><div class="rdSide"><div class="rdHint"></div><div class="rdBtns"></div><div class="rdYield"></div></div></div>`;
  const hubEl=el.querySelector('.rdHub'),hintEl=el.querySelector('.rdHint'),btnEl=el.querySelector('.rdBtns'),yEl=el.querySelector('.rdYield');
  const cv=document.createElement('canvas');cv.width=cv.height=560;cv.style.cssText='width:100%;height:100%;display:block;touch-action:none';G.views.push(cv);
  let hubKey='',hpEl=null;
  function chrome(){const k=G.stabs+'|';if(k===hubKey)return;hubKey=k;
    if(!o.hub){if(!cv.parentNode){hubEl.className='rdHub bare';hubEl.appendChild(cv)}return}
    hubEl.innerHTML=RH.hub({base:o.base,dial:{},stab:{t:String(G.stabs)},hp:1,heart:{fill:0.6,cls:'fill'},lance:{}});
    const d=hubEl.querySelector('.disc');d.innerHTML='';d.appendChild(cv);d.style.cursor='crosshair';hpEl=hubEl.querySelector('.hpN b');
    const sb=hubEl.querySelector('.sqAb[title^="Stabilizer"]');if(sb)sb.onclick=e=>{e.stopPropagation();pin()}}
  function newVein(){const R=rng(G.seed++);const rnd=(a,b)=>a+R()*(b-a);
    const spots=[];['raw','clear','pure','raw','clear','pure'].forEach(tier=>{const r0=TIER[tier].r;
      for(let t=0;t<600;t++){const a=rnd(0,TAU),d=rnd(0.3,0.72),x=Math.cos(a)*d,y=Math.sin(a)*d;
        if(spots.some(s=>Math.hypot(x-s.x,y-s.y)<r0+s.r0+0.07))continue;
        spots.push({x,y,r0,r:r0,tier,gt:Math.floor(rnd(0,37)),known:tier==='raw'});break}});
    const reds=[];spots.filter(s=>s.tier!=='raw').forEach(p=>{if(reds.length>=3)return;for(let t=0;t<300;t++){const a=rnd(0,TAU),rr=rnd(0.1,0.13),d=p.r0+rr+rnd(0.03,0.09),x=p.x+Math.cos(a)*d,y=p.y+Math.sin(a)*d;
        if(Math.hypot(x,y)>0.82||spots.some(s=>Math.hypot(x-s.x,y-s.y)<s.r0+rr+0.02)||reds.some(s=>Math.hypot(x-s.x,y-s.y)<s.r+rr))continue;reds.push({x,y,r:rr});break}});
    const a0=rnd(0,TAU),sp=o.spread; // where the Stabilizer hotspots stand round the vein: this is what shapes the reach
    const hots=[0,1,2].map(i=>sp==='wide'?{a:a0+i*TAU/3+rnd(-0.1,0.1),rad:OUT}:sp==='tight'?{a:a0+i*TAU/3+rnd(-0.2,0.2),rad:0.27}:sp==='long'?{a:a0+[0,Math.PI,Math.PI/2][i],rad:[OUT,OUT,0.2][i]}:{a:a0+i*TAU/3+rnd(-0.5,0.5),rad:rnd(0.36,OUT)});hots.forEach(h=>h.pin=false);
    const dr=[0,1].map(()=>({f1:rnd(0.5,0.8),p1:rnd(0,TAU),f2:rnd(1.1,1.7),p2:rnd(0,TAU)}));
    Object.assign(G,{spots,reds,hots,dr,phase:'aim1',t:0,ang:rnd(0,TAU),u:0,dir:1,k:1,Z:1,C:{x:0,y:0},p0:{x:0,y:0},S:{x:0,y:0,vx:0,vy:0},W:{x:0,y:0},aim:{x:0,y:0},wn:{x:0,y:0},sig:0.17,clock:0,clockMax:1,rupt:0,stabs:3,over:0,cur:null,held:false,msg:'',flash:0,share:{},shareT:0,zt:0});
    if(o.pins!=null)for(let i=0;i<o.pins;i++)pin()}
  const at=u=>({x:Math.cos(G.ang)*RIM*u,y:Math.sin(G.ang)*RIM*u});
  const spotAt=p=>G.spots.find(s=>Math.hypot(p.x-s.x,p.y-s.y)<s.r);
  const inRed=p=>G.reds.some(s=>Math.hypot(p.x-s.x,p.y-s.y)<s.r);
  const hotPos=h=>({x:Math.cos(h.a)*h.rad,y:Math.sin(h.a)*h.rad});
  const vein=()=>({x:G.C.x+G.S.x/G.Z,y:G.C.y+G.S.y/G.Z}); // where on the vein the puck is
  // the steering puck's reach: the shape between the middle of the disc and every pinned Stabilizer. None pinned is
  // a small dot of play, one is a line, two or three a triangle (or a four-sided shape when the middle lies outside)
  function reach(){const P=[{x:0,y:0},...G.hots.filter(h=>h.pin).map(hotPos)];if(P.length<3)return P;
    P.sort((a,b)=>a.x-b.x||a.y-b.y);const cr=(o,a,b)=>(a.x-o.x)*(b.y-o.y)-(a.y-o.y)*(b.x-o.x),lo=[],up=[];
    for(const q of P){while(lo.length>1&&cr(lo[lo.length-2],lo[lo.length-1],q)<=0)lo.pop();lo.push(q)}
    for(const q of P.slice().reverse()){while(up.length>1&&cr(up[up.length-2],up[up.length-1],q)<=0)up.pop();up.push(q)}
    lo.pop();up.pop();return lo.concat(up)}
  function clampTri(p){const H=reach(),n=H.length,d0=Math.hypot(p.x,p.y),dot={x:p.x/(d0||1)*DOT,y:p.y/(d0||1)*DOT};if(d0<=DOT)return null;if(n===1)return dot; // (the dot of play round the middle is always there)
    let inside=n>2,best=null,bd=1e9;
    for(let i=0;i<(n===2?1:n);i++){const a=H[i],b=H[(i+1)%n],ex=b.x-a.x,ey=b.y-a.y;if(n>2&&ex*(p.y-a.y)-ey*(p.x-a.x)<0)inside=false;
      const t=Math.max(0,Math.min(1,((p.x-a.x)*ex+(p.y-a.y)*ey)/(ex*ex+ey*ey||1))),qx=a.x+ex*t,qy=a.y+ey*t,d=Math.hypot(p.x-qx,p.y-qy);if(d<bd){bd=d;best={x:qx,y:qy}}}
    return inside||bd<1e-4?null:bd<d0-DOT?best:dot}
  function land(){const p=at(G.u);G.p0=p;G.flash=1;
    if(inRed(p)){G.phase='rupt';G.S={x:p.x,y:p.y,vx:0,vy:0};G.msg='Struck red ground: the vein ruptured.';return}
    const s=spotAt(p);G.sig=TURB[s?s.tier:'raw'];G.phase='zoom';G.zt=0;G.msg=s?'Struck '+TIER[s.tier].n+'. Zooming in on it.':'Struck bare rock. Zooming in.'}
  function press(){const p=G.phase;if(p==='aim1'){G.phase='aim2';G.u=0;G.dir=1;G.held=true}else if(p==='done')bank();else if(p==='rupt'||p==='banked')newVein()}
  function release(){if(G.phase==='aim2'&&G.held){G.held=false;land()}}
  const best=()=>{let b=null;for(const k in G.share)if(k!=='bare'&&(!b||G.share[k]>G.share[b]))b=k;const bare=G.share.bare||0;return b&&G.share[b]>=bare*0.5?b:null};
  function bank(){const b=best();G.phase='banked';G.msg=b?'Banked: '+TIER[b].n+' ('+Math.round(G.share[b]/G.shareT*100)+'% of the drill).':'Banked: bare rock, Dat only.'}
  function pin(h){if(G.phase==='done'||G.phase==='rupt'||G.phase==='banked'||G.stabs<=0)return;h=h||G.hots.find(x=>!x.pin);if(!h||h.pin)return;h.pin=true;G.stabs--;
    const P=vein(),q=G.spots.filter(s=>!s.known).sort((a,b)=>Math.hypot(a.x-P.x,a.y-P.y)-Math.hypot(b.x-P.x,b.y-P.y))[0];if(q)q.known=true}
  const pins=()=>G.hots.filter(h=>h.pin).length;
  function step(dt){G.t+=dt;G.flash=Math.max(0,G.flash-dt*2.5);const S=G.S,drilling=G.phase==='drill'||G.phase==='zoom'||G.phase==='done'||G.phase==='banked';
    G.spots.forEach(s=>s.r=s.r0*G.k);
    if(G.phase==='aim1'||G.phase==='aim2'){G.k=Math.max(0.6,G.k-0.022*dt);
      if(G.phase==='aim1')G.ang+=2.3*dt;else{G.u+=G.dir*1.2*dt;if(G.u>=1){G.u=1;G.dir=-1}if(G.u<=0){G.u=0;G.dir=1}}
      if(o.auto)autoAim()}
    else if(G.phase==='zoom'){G.zt=Math.min(1,G.zt+dt/0.7);const e=G.zt*G.zt*(3-2*G.zt);G.Z=1+(ZOOM-1)*e;G.C={x:G.p0.x*e,y:G.p0.y*e};S.x=S.y=0;G.W.x=G.W.y=G.aim.x=G.aim.y=G.wn.x=G.wn.y=0;
      // (while it zooms the puck is drawn where it landed, sliding to the middle)
      if(G.zt>=1){G.phase='drill';G.t=0;G.clockMax=G.clock=30;G.msg='The needle sways. It settles where the white puck is: drag that inside its reach to bring the needle onto the spot.';G.mt=0}}
    else if(G.phase==='drill'){const W=G.W,K=G.keys,hold=pins();
      if(o.auto){const tg=autoTarget();if(tg){W.x+=(tg.x-W.x)*Math.min(1,dt*5);W.y+=(tg.y-W.y)*Math.min(1,dt*5)}}
      else if(G.target){W.x+=(G.target.x-W.x)*Math.min(1,dt*18);W.y+=(G.target.y-W.y)*Math.min(1,dt*18)}
      W.x+=((K.d||K.arrowright?1:0)-(K.a||K.arrowleft?1:0))*1.1*dt;W.y+=((K.s||K.arrowdown?1:0)-(K.w||K.arrowup?1:0))*1.1*dt;
      const c=clampTri(W);G.edge=!!c;if(c){W.x=c.x;W.y=c.y}
      // the game's own needle, in two directions: the white puck is where the needle comes to rest. The needle is
      // sprung toward an aim point that catches up with the white puck over STEER_LAG seconds; the turbulence is a
      // smooth sway that turns round every NEEDLE_SWAY_T seconds; each Stabilizer stiffens the spring and calms the sway
      const lean=Math.min(1,Math.hypot(W.x,W.y)/0.8),Kn=(K_BASE+K_STAB*hold)*(1-STEER_WOBBLE*lean),se=G.sig/(1+STAB_CALM*hold),sw=se*Math.sqrt(Kn/2),A=G.aim,N=G.wn,la=Math.min(1,dt/STEER_LAG);
      A.x+=(W.x-A.x)*la;A.y+=(W.y-A.y)*la;
      N.x+=-N.x*dt/SWAY_T+sw*Math.sqrt(2*dt/SWAY_T)*gauss();N.y+=-N.y*dt/SWAY_T+sw*Math.sqrt(2*dt/SWAY_T)*gauss();
      S.x+=(-Kn*(S.x-A.x)+N.x)*dt;S.y+=(-Kn*(S.y-A.y)+N.y)*dt;
      const nr=Math.hypot(S.x,S.y);if(nr>0.9){S.x*=0.9/nr;S.y*=0.9/nr}
      const P=vein(),s=spotAt(P);G.cur=s||null;if(s)s.known=true;const key=s?s.tier:'bare';G.share[key]=(G.share[key]||0)+dt;G.shareT+=dt;
      G.reds.forEach(r=>r.r+=0.003*dt);
      G.rupt=Math.max(0,Math.min(1,G.rupt+(inRed(P)?dt/1.5:-dt/3)));
      G.clock-=dt;if(G.t-(G.mt||0)>4)G.msg='';
      if(G.rupt>=1){G.phase='rupt';G.msg='Held in the red too long: the vein ruptured.'}
      else if(G.clock<=0){G.clock=0;bank()}
      if(o.auto&&o.pins==null&&G.stabs>0&&Math.random()<dt*0.2)pin()}
    else if(o.auto&&(G.phase==='done'||G.phase==='banked'||G.phase==='rupt')){G.idle=(G.idle||0)+dt;if(G.idle>2.2){G.idle=0;press()}}}
  // the demo player: steers for the spot it is on, else the nearest one
  function autoTarget(){const P=vein(),s=G.spots.slice().sort((a,b)=>Math.hypot(a.x-P.x,a.y-P.y)-Math.hypot(b.x-P.x,b.y-P.y))[0];return s?{x:(s.x-G.C.x)*G.Z,y:(s.y-G.C.y)*G.Z}:null}
  function autoAim(){if(G.t<1.2)return;const hit=p=>!inRed(p)&&G.spots.some(s=>s.tier!=='raw'&&Math.hypot(p.x-s.x,p.y-s.y)<s.r*0.55);
    if(G.phase==='aim1'){for(let u=0.15;u<1;u+=0.05)if(hit(at(u))){press();break}}else if(hit(at(G.u)))release()}

  function draw(c){const W=c.width,x=c.getContext('2d'),R=W/2,Z=G.Z,C=G.C,px=v=>R+v*R,sc=v=>v*R,vx=q=>R+(q-C.x)*Z*R,vy=q=>R+(q-C.y)*Z*R,vr=r=>r*Z*R;
    x.clearRect(0,0,W,W);x.save();x.beginPath();x.arc(R,R,R,0,TAU);x.clip();
    x.fillStyle='#07090c';x.fillRect(0,0,W,W);
    // the vein: this is the only layer that zooms
    x.beginPath();x.arc(vx(0),vy(0),vr(1),0,TAU);x.fillStyle='#0b0f14';x.fill();
    x.strokeStyle='#1d252e';x.lineWidth=W/280;[0.165,0.33,0.495,0.66,0.8,RIM].forEach((r,i)=>{if(i%2===0&&Z<1.6)return;x.beginPath();x.arc(vx(0),vy(0),vr(r),0,TAU);x.stroke()});
    for(let i=0;i<(Z<1.6?4:12);i++){const a=i*TAU/(Z<1.6?4:12);x.beginPath();x.moveTo(vx(0),vy(0));x.lineTo(vx(Math.cos(a)),vy(Math.sin(a)));x.stroke()}
    G.reds.forEach(r=>{x.beginPath();x.arc(vx(r.x),vy(r.y),vr(r.r),0,TAU);x.fillStyle='rgba(200,48,36,.5)';x.fill();x.strokeStyle='#ff5c4d';x.lineWidth=W/200;x.stroke()});
    G.spots.forEach(s=>{const Cc=TIER[s.tier].c,cx=vx(s.x),cy=vy(s.y),r=vr(s.r);if(cx<-r||cy<-r||cx>W+r||cy>W+r)return;
      x.beginPath();x.arc(cx,cy,r,0,TAU);x.fillStyle=Cc+(s===G.cur?'5c':'38');x.fill();x.strokeStyle=Cc;x.lineWidth=W/170;x.stroke();
      const g=r*1.25;if(s.known&&tilesOK){const tw=tiles.width/8,th=tiles.height/5;x.save();x.beginPath();x.arc(cx,cy,r*0.86,0,TAU);x.clip();x.drawImage(tiles,(s.gt%8)*tw,Math.floor(s.gt/8)*th,tw,th,cx-g/2,cy-g/2,g,g);x.restore()}
      else if(!s.known){x.fillStyle=Cc;x.font=`700 ${r*1.1}px ui-monospace,Consolas,monospace`;x.textAlign='center';x.textBaseline='middle';x.fillText('?',cx,cy+r*0.06)}});
    // everything from here keeps its size: the triangle the puck may move in, the Stabilizer dots, the puck
    const drill=G.phase==='drill'||G.phase==='done'||G.phase==='banked',H=G.hots.map(hotPos),RC=reach();
    x.strokeStyle='#2c3a47';x.lineWidth=W/300;x.setLineDash([W/70,W/70]);x.beginPath();H.forEach((q,i)=>i?x.lineTo(px(q.x),px(q.y)):x.moveTo(px(q.x),px(q.y)));x.closePath();x.stroke();x.setLineDash([]);
    x.strokeStyle=drill&&G.edge?'#cfe9ff':'#5d7f9c';x.lineWidth=W/200;x.fillStyle='rgba(94,200,255,.09)';
    x.beginPath();x.arc(R,R,sc(DOT),0,TAU);x.fill();x.stroke();if(RC.length>1){x.beginPath();RC.forEach((q,i)=>i?x.lineTo(px(q.x),px(q.y)):x.moveTo(px(q.x),px(q.y)));x.closePath();x.fill();x.stroke()}
    G.hots.forEach((h,i)=>{const q=H[i],cx=px(q.x),cy=px(q.y),r=sc(0.062);
      x.beginPath();x.arc(cx,cy,r,0,TAU);x.fillStyle=h.pin?'#7fd88a':'#141a21';x.fill();x.strokeStyle=h.pin?'#c9f5cf':GOLD;x.lineWidth=W/220;x.stroke();
      const lr=h.rad+(h.rad>0.6?-0.19:0.17);x.fillStyle=h.pin?'#7fd88a':'#cfd8e0';x.font=`700 ${sc(0.095)}px ui-monospace,Consolas,monospace`;x.textAlign='center';x.textBaseline='middle';x.fillText('S'+(i+1),px(Math.cos(h.a)*lr),px(Math.sin(h.a)*lr))});
    const pr=sc(0.075);let PX=R,PY=R;
    if(G.phase==='aim1'||G.phase==='aim2'){const e=at(1);
      for(let i=1;i<=6&&G.phase==='aim1';i++){const a=G.ang-i*0.07;x.strokeStyle=`rgba(242,182,60,${0.16-i*0.024})`;x.lineWidth=W/110;x.beginPath();x.moveTo(R,R);x.lineTo(px(Math.cos(a)*RIM),px(Math.sin(a)*RIM));x.stroke()}
      x.strokeStyle=GOLD;x.lineWidth=W/150;x.beginPath();x.moveTo(R,R);x.lineTo(px(e.x),px(e.y));x.stroke();x.fillStyle=GOLD;x.beginPath();x.arc(R,R,W/110,0,TAU);x.fill();
      if(G.phase==='aim2'){const q=at(G.u);PX=px(q.x);PY=px(q.y);puck(x,PX,PY,pr,W,null)}}
    else{if(G.phase==='zoom'||G.phase==='rupt'&&G.Z===1){PX=vx(G.p0.x);PY=vy(G.p0.y)}else{PX=px(G.S.x);PY=px(G.S.y)}
      if(drill){const wx=px(G.W.x),wy=px(G.W.y),wr=sc(0.055); // the steering puck: a white ring on a stalk from the middle
        x.strokeStyle='rgba(207,233,255,.6)';x.lineWidth=W/220;x.beginPath();x.moveTo(R,R);x.lineTo(wx,wy);x.stroke();x.fillStyle='#cfe9ff';x.beginPath();x.arc(R,R,W/160,0,TAU);x.fill();
        x.strokeStyle='rgba(242,182,60,.5)';x.lineWidth=W/260;x.setLineDash([W/110,W/110]);x.beginPath();x.moveTo(wx,wy);x.lineTo(PX,PY);x.stroke();x.setLineDash([]); // the pull on the needle
        x.strokeStyle='#cfe9ff';x.beginPath();x.arc(wx,wy,wr,0,TAU);x.fillStyle='rgba(13,18,23,.85)';x.fill();x.strokeStyle='#cfe9ff';x.lineWidth=W/130;x.stroke();x.fillStyle='#cfe9ff';x.beginPath();x.arc(wx,wy,wr*0.3,0,TAU);x.fill()}
      puck(x,PX,PY,pr,W,G.cur&&G.phase==='drill'?TIER[G.cur.tier].c:null)}
    if(G.flash>0){x.strokeStyle=`rgba(255,243,208,${G.flash})`;x.lineWidth=W/120;x.beginPath();x.arc(PX,PY,pr+sc(0.3)*(1-G.flash),0,TAU);x.stroke()}
    if(G.rupt>0||G.phase==='rupt'){x.fillStyle=`rgba(255,60,40,${G.phase==='rupt'?0.35:G.rupt*(0.25+0.15*Math.sin(G.t*14))})`;x.fillRect(0,0,W,W)}
    if(G.phase==='drill'||G.phase==='done'){x.strokeStyle='#26303a';x.lineWidth=W/50;x.beginPath();x.arc(R,R,R-W/100,0,TAU);x.stroke();x.strokeStyle=GOLD;x.beginPath();x.arc(R,R,R-W/100,Math.PI*0.75,Math.PI*0.75+TAU*(1-G.clock/G.clockMax));x.stroke()}
    x.restore()}
  function puck(x,cx,cy,r,W,glow){if(glow){x.strokeStyle=glow;x.lineWidth=W/90;x.beginPath();x.arc(cx,cy,r*1.55,0,TAU);x.stroke()}
    x.fillStyle=GOLD;x.strokeStyle='#fff3d0';x.lineWidth=W/170;x.beginPath();x.arc(cx,cy,r,0,TAU);x.fill();x.stroke();x.fillStyle='#0b0f14';x.beginPath();x.arc(cx,cy,r*0.28,0,TAU);x.fill()}
  const pct=k=>Math.round((G.share[k]||0)/(G.shareT||1)*100);
  const yields=()=>['pure','clear','raw'].filter(k=>pct(k)>0).map(k=>`<span style="color:${TIER[k].c}">${TIER[k].n} · ${pct(k)}%</span>`).join('  ')+(pct('bare')>0?`  <span style="color:#5d6b78">rock · ${pct('bare')}%</span>`:'')||'<span style="color:#5d6b78">nothing yet</span>';
  function ui(){chrome();const p=G.phase;
    const hint=G.msg||(p==='aim1'?'Press and hold F when the line points where you want…':p==='aim2'?'…and let go when the puck is on the spot.':p==='drill'?(G.rupt>0.05?'In the red! Pull it out.':G.edge?'The white puck is at the edge of its reach'+(G.stabs>0?'. Pin a Stabilizer (E, or click a gold dot) to stretch the reach out to it.':': the needle can rest no further out with this set-up.'):G.stabs>0?'Each Stabilizer you pin (E, or click a gold dot) stretches the reach and steadies the needle.':'Hold the needle on the spot.'):p==='done'?'The vein is spent.':'');
    if(hintEl.textContent!==hint)hintEl.textContent=hint;
    const b=p==='done'?'<button data-a="bank">Bank it <kbd>F</kbd></button>':p==='rupt'||p==='banked'?'<button data-a="new">Next vein <kbd>F</kbd></button>':p==='drill'||p==='zoom'?'':`<button data-a="strike">Strike <kbd>F</kbd></button>`;
    if(btnEl.dataset.k!==b){btnEl.dataset.k=b;btnEl.innerHTML=b}
    const y=p==='aim1'||p==='aim2'?`<span style="color:#9fb3c6">spots ${Math.round(G.k*100)}% wide</span>`:yields();if(yEl.dataset.k!==y){yEl.dataset.k=y;yEl.innerHTML=y}
    if(hpEl){const cur=G.cur,t=p==='drill'?(G.rupt>0.05?'IN THE RED':cur?TIER[cur.tier].n.toUpperCase()+' · '+pct(cur.tier)+'%':'BARE ROCK'):p==='aim1'?'HOLD F':p==='aim2'?'LET GO':p==='zoom'?'STRUCK':p==='done'?'F BANK':p==='rupt'?'RUPTURED · F':'BANKED · F';
      if(hpEl.textContent!==t){hpEl.textContent=t;hpEl.style.color=p==='drill'&&G.rupt>0.05||p==='rupt'?'#ff5c4d':p==='drill'&&cur?TIER[cur.tier].c:p==='drill'?'#9fb3c6':'#f2b63c'}}}
  const pos=e=>{const r=cv.getBoundingClientRect();return {x:((e.clientX-r.left)/r.width*2-1),y:((e.clientY-r.top)/r.height*2-1)}};
  cv.addEventListener('pointerdown',e=>{e.preventDefault();cv.setPointerCapture(e.pointerId);const p=pos(e);
    const h=G.hots.find(h=>!h.pin&&Math.hypot(hotPos(h).x-p.x,hotPos(h).y-p.y)<0.13);
    if(G.phase==='drill'){if(h)pin(h);else G.target=p}else if(h&&G.phase==='zoom')pin(h);else press()});
  cv.addEventListener('pointermove',e=>{if(G.target)G.target=pos(e)});
  const up=()=>{G.target=null;release()};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
  btnEl.addEventListener('pointerdown',e=>{const a=e.target.closest('button');if(!a)return;press()});
  btnEl.addEventListener('pointerup',release);
  el.addEventListener('pointerdown',()=>{document.querySelectorAll('.rdWrap').forEach(w=>w.classList.remove('on'));el.querySelector('.rdWrap').classList.add('on');mount.active=G});
  if(!mount.keys){mount.keys=true;
    addEventListener('keydown',e=>{const g=mount.active;if(!g||e.repeat&&(e.key==='f'||e.key===' '))return;const k=e.key.toLowerCase();g.keys[k]=true;
      if(k==='f'||k===' '){e.preventDefault();g.press()}else if(k==='e')g.pin();else if(k==='r')g.newVein();else if(k.startsWith('arrow'))e.preventDefault()});
    addEventListener('keyup',e=>{const g=mount.active;if(!g)return;const k=e.key.toLowerCase();g.keys[k]=false;if(k==='f'||k===' ')g.release()})}
  Object.assign(G,{press,release,pin,newVein,step,draw,vein});
  newVein();let last=performance.now();
  (function loop(now){const dt=Math.min(0.05,(now-last)/1000);last=now;step(dt);G.views.forEach(draw);ui();requestAnimationFrame(loop)})(last);
  if(!mount.active&&!o.auto)mount.active=G;
  return G}
window.RZ={mount};
})();
