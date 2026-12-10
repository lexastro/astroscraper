// Shared parts for the Rig hub + compact drill strip concepts (concepts/rig-hud.html and its full-screen mocks).
// Everything here is drawn from a plain state object, so a page can show any moment of a drill.
(function(){
const SV=(i,cls='')=>`<svg viewBox="0 0 48 48" aria-hidden="true"${cls?` class="${cls}"`:''}>${i}</svg>`;
// the chosen icons (concepts/ship-rig-icons.html): Rig "Drilling", Stabilizer "Field", Relay "Chain"; the Probe is an eye
const IC={
  rig:'<polygon points="17,3 31,3 29,17 19,17" fill="currentColor"/><path d="M18 15 L9 27 M30 15 L39 27" fill="none" stroke="currentColor" stroke-width="4"/><polygon points="21,19 27,19 25.5,38 22.5,38" fill="currentColor"/><ellipse cx="24" cy="40" rx="19" ry="6" fill="none" stroke="currentColor" stroke-width="3.5"/>',
  stab:'<path d="M4 40 C4 6 44 6 44 40" fill="none" stroke="currentColor" stroke-width="4"/><path d="M24 22 V40" fill="none" stroke="currentColor" stroke-width="6"/><circle cx="24" cy="18" r="5" fill="currentColor"/><path d="M2 44 H46" fill="none" stroke="currentColor" stroke-width="3.5"/>',
  relay:'<path d="M9 36 L24 12 L39 36" fill="none" stroke="currentColor" stroke-width="4"/><circle cx="9" cy="37" r="7" fill="currentColor"/><circle cx="24" cy="11" r="7" fill="currentColor"/><circle cx="39" cy="37" r="7" fill="currentColor"/>',
  probe:'<path d="M3 24 C12 10 36 10 45 24 C36 38 12 38 3 24Z" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/><circle cx="24" cy="24" r="9" fill="currentColor"/><circle cx="27" cy="21" r="3" fill="#0d1217"/>',
  heart:'<path d="M24 5 L31 17 L24 29 L17 17Z" fill="currentColor"/><path d="M9 21 L18 25 L16 41 L7 34Z" fill="currentColor"/><path d="M39 21 L30 25 L32 41 L41 34Z" fill="currentColor"/><circle cx="24" cy="38" r="4" fill="currentColor" opacity=".7"/>',
  lance:'<path d="M24 3 L35 17 H28 V29 H20 V17 H13Z" fill="currentColor"/><path d="M21 33 H27 L26 45 H22Z" fill="currentColor" opacity=".6"/>',
  build:'<rect x="5" y="5" width="16" height="16" rx="2" fill="currentColor"/><rect x="27" y="5" width="16" height="16" rx="2" fill="none" stroke="currentColor" stroke-width="4"/><rect x="5" y="27" width="16" height="16" rx="2" fill="none" stroke="currentColor" stroke-width="4"/><rect x="27" y="27" width="16" height="16" rx="2" fill="currentColor"/>',
  drones:'<path transform="scale(3)" d="M10.6 1.2a4.2 4.2 0 0 0-4.1 5.4L1.6 11.5a1.6 1.6 0 0 0 2.3 2.3l4.9-4.9a4.2 4.2 0 0 0 5.4-4.1l-2.4 2.4-2.1-.6-.6-2.1 2.4-2.4a4.2 4.2 0 0 0-.9-.1z" fill="currentColor"/>',
  store:'<g transform="scale(3)"><path d="M1.5 9.2h6v5.3h-6zM8.5 9.2h6v5.3h-6zM4.8 3.2h6.4v5h-6.4z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></g>',
  turret:'<path d="M8 42 H40 L35 30 H13Z" fill="currentColor"/><rect x="15" y="17" width="18" height="12" rx="2" fill="currentColor"/><path d="M24 19 V4" stroke="currentColor" stroke-width="6"/>',
  wall:'<path d="M4 12 H44 V40 H4Z M4 26 H44 M17 12 V26 M31 12 V26 M24 26 V40" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/>',
  buildx:'<path d="M12 12 L36 36 M36 12 L12 36" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>',
  down:'<path d="M12 18 L24 30 L36 18" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
  up:'<path d="M12 30 L24 18 L36 30" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
};
const AB={heart:{n:'Lantern Heart',c:'#ff5c4d',k:'K'},lance:{n:'Lance Graft',c:'#ffd9a0',k:'J'},stab:{n:'Stabilizer',c:'#b48bff',k:'E'},probe:{n:'Probe',c:'#8fe3ff',k:'G'},build:{n:'Build',c:'#f2b63c',k:'B'},buildx:{n:'Close the build options',c:'#f2b63c',k:'B'},turret:{n:'Turret',c:'#f2b63c',k:'T'},wall:{n:'Wall',c:'#f2b63c',k:'Q'},relay:{n:'Relay',c:'#f2b63c',k:'V'},drones:{n:'Repair drones',c:'#7fd88a',k:''},store:{n:"The Rig's storage",c:'#cfe9ff',k:''}};
// a squad-card ability button (the game's .sqAb). st: {fill, cls:'cd'|'act'|'aim'|'full'|'fill', t}
function ab(k,st={},extra='',dk){const A=AB[k];
  return `<button type="button" data-k="${dk||k}" class="sqAb ${st.cls||''}" style="--kc:${A.c};${extra}" title="${A.n}${A.k?' ('+A.k+')':''}"><i style="width:${Math.round((st.fill||0)*100)}%"></i><b>${SV(IC[k])}</b><span>${st.t||''}</span>${st.c!=null?`<em>${st.c}</em>`:''}</button>`}
const hpCol=h=>h<0.35?'#ff4a3d':h<0.65?'#e8c46a':'#7fd88a';
const HPMAX=450;

// ---------- the hub ----------
// buttons sit on a circle round the portrait; all of them swung to the left, so the right-most one stays well clear of
// the squad cards. The lower-left one folds the row of cards (it replaces the chevron left of the row).
const CX=92,CY=92,RB=67;
const SPOTS={fold:119,stab:140,probe:160,build:180,heart:200,lance:220}; // degrees, clockwise from 3 o'clock
const spot=(d,r=RB)=>{const a=d*Math.PI/180;return [CX+Math.cos(a)*r-11,CY+Math.sin(a)*r-11]};
function hub(s={}){s={hp:1,img:'rig-heart',heart:{fill:0.7,cls:'fill'},lance:{},stab:{t:'3'},probe:{t:'3'},build:{t:'5'},drones:{t:'2'},store:{t:'0/8'},drill:0,...s};
  const R=47.5,C=2*Math.PI*R,arc=0.75,hp=s.hp,col=!!s.folded,steer=s.dial;
  // the buttons follow one another round the arc from 140 degrees; opening Build turns its button into a close button and
  // slips three larger options in after it, pushing the rest further round
  const OPT=['turret','wall','relay'],keys=s.buildOpen?['stab','probe','build',...OPT,'heart','lance']:['stab','probe','build','heart','lance'];let ang=140,prev=0;
  const btns=keys.map(k=>{const big=OPT.includes(k),h=big?13.5:10;ang+=prev?prev+h:0;prev=h;const [x,y]=spot(ang,big?RB+4:RB);const ex=`--a:${ang};--kc:${big?'#cfd8e0':'#93a4b3'};position:absolute;left:${x}px;top:${y}px;z-index:3`;
    return big?ab(k,{cls:'bopt',t:AB[k].k,c:{turret:2,relay:3}[k]},ex):k==='build'&&s.buildOpen?ab('buildx',{cls:'act'},ex,'build'):ab(k,s[k],ex)}).join('');
  const [fx,fy]=spot(SPOTS.fold);
  return `<div class="rhHub${s.hit?' hit':''}${s.sel?' sel':''}${col?' folded':''}${steer?' steer':''}" title="The Rig: click to select it, double-click to find it">
   <svg class="ring" viewBox="0 0 100 100"><circle cx="50" cy="50" r="${R}" fill="none" stroke="#1c232c" stroke-width="2.6" stroke-dasharray="${C*arc} ${C}" transform="rotate(135 50 50)" stroke-linecap="round"/>
    <circle cx="50" cy="50" r="${R}" fill="none" stroke="${hpCol(hp)}" stroke-width="2.6" stroke-dasharray="${C*arc*hp} ${C}" transform="rotate(135 50 50)" stroke-linecap="round"/>
    ${s.drill?`<circle cx="50" cy="50" r="${R-3}" fill="none" stroke="#f2b63c" stroke-width="1.6" stroke-dasharray="${2*Math.PI*(R-3)*s.drill} 999" transform="rotate(135 50 50)"/>`:''}</svg>
   ${steer?dial(s.dial):`<div class="disc" style="background-image:url(${s.base||''}rig-tile/${s.img}.webp)"></div>`}
   ${col?'':btns}
   ${col?'':[['drones',24,'Repair drones: click to choose how many look after the Rig'],['store',47,"The Rig's storage: click to see what it holds"]].map(([k,a,t])=>{const [x,y]=spot(a);return `<span class="rhFix" style="left:${x}px;top:${y}px" title="${t}">${SV(IC[k])}<b>${s[k].t}</b></span>`}).join('')}
   <button type="button" class="rhFold" style="left:${col?2:fx}px;top:${col?'auto':fy+'px'}" title="${col?'Show the squad cards in full':'Fold the squad cards down'}">${SV(col?IC.up:IC.down)}</button>
   <span class="hpN"><b>${Math.round(hp*HPMAX)}</b></span></div>`}
// the steering pad, moved into the hub's disc while the needle needs steering: drag the gold weight; the hotspots
// drift round it and the pinned Stabilizers hold theirs
function dial(d){const w=d.w||[0.2,-0.3];const P=(x,y)=>[42+x*34,42+y*34];const [wx,wy]=P(...w);
  return `<div class="disc dial"><svg viewBox="0 0 84 84"><circle cx="42" cy="42" r="40" fill="#0b0f14"/><circle cx="42" cy="42" r="34" fill="none" stroke="#26303a" stroke-width="1"/><circle cx="42" cy="42" r="17" fill="none" stroke="#1d252e" stroke-width="1"/>
    <path d="M42 6 V78 M6 42 H78" stroke="#1d252e" stroke-width="1"/>
    ${(d.hot||[]).map(([x,y,pin])=>{const [hx,hy]=P(x,y);return pin?`<g transform="translate(${hx-6} ${hy-6}) scale(.25)" color="#b48bff">${IC.stab}</g><circle cx="${hx}" cy="${hy}" r="8" fill="none" stroke="#b48bff" stroke-width="1"/>`:`<circle cx="${hx}" cy="${hy}" r="5" fill="none" stroke="#f2b63c" stroke-width="1.3" stroke-dasharray="2 2"/>`}).join('')}
    <path d="M42 42 L${wx} ${wy}" stroke="#f2b63c" stroke-width="1" opacity=".5"/><circle cx="${wx}" cy="${wy}" r="6" fill="#f2b63c" stroke="#fff3d0" stroke-width="1.2"/></svg>
    <span class="dlab">STEER</span></div>`}

// ---------- the drill strip ----------
// One line over the top bar. Left: the phase and the clock, and what the needle is earning. Middle: the meter itself,
// each band carrying its reward (a gear tile, or ? until a Stabilizer reveals it). Then the three Stabilizers as small
// squares in their state colour with a health bar, and the button the moment calls for (Strike / Bank it / Overdrill).
// The extraction line runs along the strip's foot. One hint line drops out underneath only while it has something to say.
const BANDC={raw:'#b3bcc6',clear:'#5ec8ff',pure:'#b48bff',rock:'#5d6b78'};
const STC={EMPTY:'#5d6b78',STEADY:'#7fd88a',LOADED:'#e8c46a',STRAINED:'#ffb36b',FAILING:'#ff5c4d',TARGETED:'#ff6a3d'};
function gearTile(gt,base){if(gt==null)return '<i class="gq">?</i>';const N=8,x=(gt%N)/(N-1)*100,y=Math.floor(gt/N)/4*100; // 37 tiles in 8 columns, 5 rows
  return `<i class="gt" style="background-image:url(${base||''}../icons/gear-tiles.webp);background-position:${x}% ${y}%"></i>`}
function strip(s={}){s={phase:'drill',prog:0.15,left:'0:45',earn:{band:'pure',pct:75},needle:0.48,bands:[],red:[],stabs:['EMPTY','EMPTY','EMPTY'],hp:[0,0,0],act:null,hint:'',cls:'',...s};
  const bands=s.bands.map(b=>`<span class="bd ${b.k}" style="left:${b.x0*100}%;width:${(b.x1-b.x0)*100}%;--bc:${BANDC[b.k]}" title="${b.k[0].toUpperCase()+b.k.slice(1)} band">${(b.x1-b.x0)>0.07?gearTile(b.gt,s.base):''}</span>`).join('')+
    s.red.map(([a,b])=>`<span class="bd red" style="left:${a*100}%;width:${(b-a)*100}%"></span>`).join('');
  const ph=s.phase==='strike'?`<b>${s.wide}%</b><em>wide</em>`:`<b>${Math.round(s.prog*100)}%</b><em>${s.left}</em>`;
  const earn=s.earn?`<span class="earn" style="color:${BANDC[s.earn.band]}">${s.earn.band.toUpperCase()}${s.earn.pct!=null?' · '+s.earn.pct+'%':''}</span>`:'<span class="earn" style="color:#5d6b78">BARE ROCK</span>';
  const stabs=s.stabs.map((st,i)=>`<span class="st${st==='EMPTY'?' empty':''}" style="--sc:${STC[st]}" title="Stabilizer ${i+1}: ${st.toLowerCase()}${st==='EMPTY'?' (fire one with E)':''}">${SV(IC.stab)}<i style="width:${Math.round(s.hp[i]*100)}%"></i></span>`).join('');
  const act=s.act?`<button type="button" class="act${s.act[2]?' alt':''}">${s.act[0]} <span class="key">${s.act[1]}</span></button>`:'';
  return `<div class="rhStrip ${s.cls}"><div class="row"><span class="ph"><span class="l1">${s.phase==='strike'?'STRIKE':'DRILLING'}</span><span class="l2">${ph}</span></span>
    <span class="mtr"><span class="trk">${bands}<span class="ndl" style="left:${s.needle*100}%"></span></span>${earn}</span>
    <span class="sts">${stabs}</span>${act}</div>
    <span class="ext"><i style="width:${s.prog*100}%"></i></span>${s.hint?`<div class="hint">${s.hint}</div>`:''}</div>`}

const CSS=`
.rhHub{--kc:#cfe9ff;position:relative;flex:none;width:166px;height:154px;margin:0;font-family:var(--mono);cursor:pointer;user-select:none;pointer-events:auto;transform-origin:100% 100%;transition:transform .2s}
.rhHub .ring{position:absolute;left:36px;top:36px;width:112px;height:112px}
.rhHub .disc{position:absolute;left:42px;top:42px;width:100px;height:100px;border-radius:50%;overflow:hidden;background:#0d1217 50% 0/116% auto no-repeat;border:1.5px solid #2c3742;box-sizing:border-box}
.rhHub .disc:not(.dial)::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,transparent 50%,rgba(13,18,23,.85))}
.rhHub .disc.dial{border-color:#f2b63c;box-shadow:0 0 10px rgba(242,182,60,.35);cursor:grab}
.rhHub .disc.dial svg{width:100%;height:100%;display:block}
.rhHub .dlab{position:absolute;left:0;right:0;top:84px;text-align:center;font-size:6.5px;letter-spacing:.14em;color:#f2b63c;opacity:.8}
.rhHub .hpN{position:absolute;left:22px;width:140px;top:137px;white-space:nowrap;text-align:center;font-size:8.5px;z-index:2;color:#cfe9ff}
.rhHub .hpN b{background:#0d1217;padding:0 4px;border-radius:2px;border:1px solid #2c3742}
.rhHub .sqAb b svg{width:15px;height:15px;margin-top:-1px}
.rhHub .sqAb.full{box-shadow:0 0 0 1px var(--kc),0 0 9px var(--kc);animation:rhFull 1.1s ease-in-out infinite}.rhHub .sqAb.full i{background:var(--kc);opacity:.55}
.rhHub .sqAb.fill i{background:var(--kc);opacity:.35}
@keyframes rhFull{50%{box-shadow:0 0 0 1px #fff,0 0 14px var(--kc)}}
.rhFold{position:absolute;z-index:3;width:14px;height:14px;margin:4px;box-sizing:border-box;padding:0;border-radius:50%;background:transparent;border:0;color:#9fb3c6;cursor:pointer;display:flex;align-items:center;justify-content:center}
.rhFold:hover{color:#fff}.rhFold svg{width:12px;height:12px}
.rhHub.sel .disc{border-color:#fff;box-shadow:0 0 0 1px #fff}
.rhHub.hit .disc{animation:sqHit .5s ease-in-out infinite}
.rhHub.steer{transform:scale(1.25);margin-left:40px}
.rhHub .sqAb span{font-size:6.5px}
.rhHub>.sqAb{transform:scale(.86)}
.rhHub>.sqAb{border-radius:50%;overflow:visible;background:#1c242e;border-color:#3a4653}.rhHub>.sqAb:hover{background:#26303a;border-color:var(--kc)}
.rhHub>.sqAb i{clip-path:circle(10px at 10px 50%)}.rhHub>.sqAb b svg{margin-top:0;width:13px;height:13px}
.rhHub>.sqAb span{left:auto;right:-2px;bottom:-2px;font-size:7.5px;line-height:9px;padding:0 2px;border-radius:5px;background:#0d1217;color:#cfd8e0;text-shadow:none}.rhHub>.sqAb span:empty{display:none}
.rhHub>.sqAb.act{background:#26303a;border-color:#cfd8e0}.rhHub>.sqAb.bopt{transform:scale(1.25);z-index:4!important}
.rhHub>.sqAb em{position:absolute;left:-2px;top:-2px;font-style:normal;font-size:6.5px;line-height:8px;min-width:8px;text-align:center;border-radius:4px;background:#f2b63c;color:#141a21}
.rhHub>.sqAb.bopt span{font-size:6.5px;line-height:8px}
.rhFix{position:absolute;z-index:3;width:22px;height:22px;box-sizing:border-box;transform:scale(.86);border-radius:50%;background:#0d1217;border:1px solid #2c3742;display:flex;align-items:center;justify-content:center;cursor:pointer;color:#7f8b98}
.rhFix:hover{background:#1c242e;color:#cfd8e0}.rhFix svg{width:12px;height:12px}
.rhFix b{position:absolute;right:-3px;bottom:-2px;font-size:7px;line-height:9px;font-weight:600;padding:0 2px;border-radius:5px;background:#0d1217;color:#cfd8e0}
.rhHub.folded{width:76px;height:64px;margin-left:auto}
.rhHub.folded .ring{left:14px;top:2px;width:58px;height:58px}
.rhHub.folded .disc{left:19px;top:7px;width:48px;height:48px}
.rhHub.folded .hpN{display:none}
.rhHub.folded .rhFold{top:40px!important;left:0!important}
/* the strip */
.rhStrip{position:relative;box-sizing:border-box;width:640px;font-family:var(--mono);color:var(--fg);background:linear-gradient(#141a21,#0e1318);border:1px solid #2c3742;border-top:2px solid var(--accent,#f2b63c);border-radius:0 0 6px 6px;box-shadow:0 6px 18px rgba(0,0,0,.45);pointer-events:auto}
.rhStrip .row{display:flex;align-items:center;gap:9px;height:44px;padding:0 9px}
.rhStrip .ph{display:flex;flex-direction:column;flex:none;width:84px;line-height:1}
.rhStrip .l1{font-size:8px;letter-spacing:.1em;white-space:nowrap;color:var(--muted,#7f8b98)}
.rhStrip .l2{display:flex;align-items:baseline;gap:4px;margin-top:3px}
.rhStrip .l2 b{font-size:17px;color:#fff}.rhStrip .l2 em{font-style:normal;font-size:10.5px;color:var(--muted,#7f8b98)}
.rhStrip .mtr{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.rhStrip .trk{position:relative;height:24px;background:#080b0f;border:1px solid #26303a;border-radius:3px;overflow:hidden}
.rhStrip .bd{position:absolute;top:2px;bottom:2px;background:color-mix(in srgb,var(--bc) 70%,#0b0e12);border-radius:2px;display:flex;align-items:center;justify-content:center}
.rhStrip .bd.red{background:#a8382c;top:0;bottom:0;border-radius:0}
.rhStrip .bd .gt{display:block;width:17px;height:17px;background-size:800% 500%;filter:drop-shadow(0 0 1px #000)}
.rhStrip .bd .gq{font-style:normal;font-size:11px;font-weight:700;color:#0b0e12;opacity:.8}
.rhStrip .ndl{position:absolute;top:-1px;bottom:-1px;width:2px;margin-left:-1px;background:#fff;box-shadow:0 0 4px #fff;z-index:2}
.rhStrip .ndl::before{content:"";position:absolute;left:-3px;top:0;border:4px solid transparent;border-top:5px solid #fff;border-bottom:0}
.rhStrip .earn{font-size:9px;font-weight:700;letter-spacing:.08em;line-height:10px;text-align:right;height:10px}
.rhStrip .sts{display:flex;gap:3px;flex:none}
.rhStrip .st{position:relative;width:26px;height:30px;box-sizing:border-box;border:1px solid var(--sc);border-radius:3px;color:var(--sc);display:flex;align-items:flex-start;justify-content:center;padding-top:2px;background:color-mix(in srgb,var(--sc) 14%,#0a0e13);cursor:pointer}
.rhStrip .st svg{width:17px;height:17px;margin-top:1px}
.rhStrip .st i{position:absolute;left:2px;bottom:2px;height:2px;background:var(--sc);border-radius:1px;max-width:calc(100% - 4px)}
.rhStrip .st.empty{border-style:dashed;opacity:.55;background:none}
.rhStrip .act{flex:none;background:var(--accent,#f2b63c);color:#1a1200;border:0;font:inherit;font-weight:700;font-size:12.5px;padding:6px 11px;border-radius:4px;cursor:pointer;animation:strikePulse .6s ease-in-out infinite alternate}
.rhStrip .act.alt{background:#7a1f16;color:#ffd9cf;border:1px solid var(--enemy,#ff5c4d);animation:none}
.rhStrip .act .key{font-size:9px;opacity:.75;border:1px solid currentColor;border-radius:3px;padding:0 3px;margin-left:2px}
@keyframes strikePulse{to{box-shadow:0 0 0 3px rgba(242,182,60,.35)}}
.rhStrip .ext{display:block;height:4px;background:#1c232c;margin:0 9px 5px;border-radius:2px;overflow:hidden}.rhStrip .ext i{display:block;height:100%;background:#f2b63c}
.rhStrip .hint{position:absolute;left:50%;top:100%;transform:translateX(-50%);margin-top:4px;white-space:nowrap;font-size:11px;color:#cfd8e0;background:rgba(14,19,24,.9);border:1px solid #2c3742;border-radius:4px;padding:2px 8px}
.rhStrip.alarm{border-color:var(--enemy,#ff5c4d);animation:rhAlarm .6s ease-in-out infinite}
.rhStrip.drift{border-color:#ffb33c;animation:rhDrift .9s ease-in-out infinite}
.rhStrip.seam{border-color:#6ff0ff;box-shadow:0 0 0 1px rgba(111,240,255,.5),0 0 18px rgba(111,240,255,.35)}
@keyframes rhAlarm{50%{box-shadow:0 0 0 1px var(--enemy,#ff5c4d),0 0 16px rgba(255,92,77,.6)}}
@keyframes rhDrift{50%{box-shadow:0 0 0 1px #ffb33c,0 0 12px rgba(255,179,60,.45)}}
`;
// a few moments of a drill, for the mocks and the sheet
const BANDS=(sh=0)=>[{k:'raw',x0:0.06+sh,x1:0.2+sh,gt:null},{k:'pure',x0:0.33+sh,x1:0.38+sh,gt:null},{k:'clear',x0:0.43+sh,x1:0.53+sh,gt:6},{k:'pure',x0:0.6+sh,x1:0.71+sh,gt:21}];
const MOMENTS={
  strike:{phase:'strike',wide:59,prog:0,needle:0.35,earn:null,bands:[{k:'rock',x0:0.06,x1:0.11},{k:'raw',x0:0.18,x1:0.27,gt:null},{k:'clear',x0:0.38,x1:0.46,gt:null},{k:'pure',x0:0.62,x1:0.69,gt:null},{k:'raw',x0:0.78,x1:0.86,gt:null}],red:[[0.52,0.58]],act:['Strike','F'],hint:'Stop the needle on the band you want: F. Red ruptures the vein.'},
  drift:{prog:0.08,left:'0:50',needle:0.57,earn:null,bands:BANDS(),red:[[0.74,1]],cls:'drift',hint:'No Stabilizers: the needle drifts freely. Fire one at a hotspot with E.'},
  steady:{prog:0.42,left:'0:31',needle:0.65,earn:{band:'pure',pct:75},bands:BANDS(),red:[[0.8,1]],stabs:['STEADY','LOADED','EMPTY'],hp:[1,0.8,0]},
  alarm:{prog:0.55,left:'0:24',needle:0.77,earn:{band:'pure',pct:61},bands:BANDS(0.02),red:[[0.8,1]],stabs:['STRAINED','TARGETED','STEADY'],hp:[0.7,0.45,1],cls:'alarm'},
  seam:{prog:0.7,left:'0:16',needle:0.47,earn:{band:'clear',pct:88},bands:BANDS(),red:[[0.82,1]],stabs:['STEADY','STEADY','FAILING'],hp:[1,0.9,0.25],cls:'seam'},
  bank:{prog:1,left:'done',needle:0.66,earn:{band:'pure',pct:72},bands:BANDS(),red:[[0.8,1]],stabs:['STEADY','STEADY','STEADY'],hp:[1,1,1],act:['Bank it','F']},
  over:{prog:1,left:'done',needle:0.66,earn:{band:'pure',pct:72},bands:BANDS(),red:[[0.8,1]],stabs:['STEADY','LOADED','STEADY'],hp:[1,0.7,1],act:['Overdrill','O',1]}
};
// a hub you can click: the chevron folds it (and tells the page, so it can fold the squad cards), Build opens its options
function live(el,s={},on={}){const st={folded:false,buildOpen:false,...s};const render=()=>{el.innerHTML=hub(st)};
  el.addEventListener('click',e=>{if(e.target.closest('.rhFold')){st.folded=!st.folded;st.buildOpen=false;render();on.fold&&on.fold(st.folded);return}
    const b=e.target.closest('.sqAb');if(!b||b.dataset.k!=='build')return;const A=q=>+q.style.getPropertyValue('--a'),old={};el.querySelectorAll('.sqAb').forEach(q=>old[q.dataset.k]=A(q));
    st.buildOpen=!st.buildOpen;render();el.querySelectorAll('.sqAb').forEach(q=>{const o=old[q.dataset.k];
      if(o!=null&&o!==A(q)){const a1=A(q),[x1,y1]=spot(a1),kf=[];for(let i=0;i<=10;i++){const [x,y]=spot(o+(a1-o)*i/10);kf.push(`${x-x1}px ${y-y1}px`)}q.animate({translate:kf},{duration:260,easing:'ease-out'})}
      else if(o==null)q.animate({opacity:[0,1],scale:[0.4,1]},{duration:260,easing:'ease-out'})})});
  render();on.fold&&on.fold(st.folded);return st}
window.RH={live,SV,IC,AB,ab,hub,strip,dial,CSS,MOMENTS,hpCol};
})();
