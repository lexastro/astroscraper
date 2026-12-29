#!/usr/bin/env python3
"""Builds dial.html: the Rig hub's dial by itself, mining one vein after another, for use in an iframe.

The dial is not drawn again here. Its code and styles are cut out of today's datascraper.html (the drawing, the strike, the
drain, the red, the queue, the steering, the vein panel, the Rig's picture), so after the game changes just run this again:

    python tools/build_dial.py

Every cut is found by its text. If a text is not in the game exactly once, the build stops and says which one.
What is written here by hand: the stand-ins for the rest of the game (STUBS) and the page round the dial with the simulated
player (DRIVER). Options on the address: ?bg=none (see-through page), ?once (stop after one vein), ?watch (ignore input),
?veins (start with the vein panel open)."""
import io, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = io.open(os.path.join(ROOT, 'datascraper.html'), encoding='utf-8', newline='').read().replace('\r\n', '\n')
LINES = SRC.split('\n')

def die(why): sys.exit('build_dial.py: ' + why + '. dial.html was not written.')
def at(start):
    """the number of the only line that begins with this text"""
    hit = [i for i, l in enumerate(LINES) if l.startswith(start)]
    if len(hit) != 1: die('%d lines begin with %r, expected 1' % (len(hit), start))
    return hit[0]
def line(start): return LINES[at(start)]
def cut(start, end, after=None, most=400):
    """from the line that begins with `start` up to, not including, the next line that begins with `end`.
    after: `start` is in the game several times; take the first one below this (unique) line."""
    if after is None: a = at(start)
    else:
        k = at(after); a = next((i for i in range(k, min(k + 60, len(LINES))) if LINES[i].startswith(start)), None)
        if a is None: die('%r not found just below %r' % (start, after))
    b = next((i for i in range(a + 1, min(a + most, len(LINES))) if LINES[i].startswith(end)), None)
    if b is None: die('the end %r not found below %r' % (end, start))
    return '\n'.join(LINES[a:b])
def swap(text, old, new):
    if text.count(old) != 1: die('%d of %r in a cut piece, expected 1' % (text.count(old), old[:80]))
    return text.replace(old, new)
def val(name):
    """one constant out of a shared line: NAME=<number, text, list or object>"""
    hit = re.findall(r'(?:^|[\s,;])' + name + r'\s*=\s*(\{[^{}]*\}|\[[^\[\]]*\]|\'[^\']*\'|[\d.]+)\s*[,;]', SRC)
    if len(hit) != 1: die('%d constants named %s, expected 1' % (len(hit), name))
    return 'const %s=%s;' % (name, hit[0])

# ---- the gear lists: only what a dial can show of a piece (its name, grade, colour, who wears it, what it does) ----
STR = r"'(?:[^'\\]|\\.)*'"
def gear(start, first, least):
    a = at(start); out = []
    for l in LINES[a + 1:a + 700]:
        if re.match(r'\s*\}', l): break
        m = re.match(r"\s*(\w+):\{(.*)$", l)
        if not m or 'shelved' in l: continue
        f = {k: re.search(r"(?:^|,)" + k + r":(" + STR + ")", m.group(2)) for k in (first, 'name', 'tier', 'col', 'solo')}
        if not all(f[k] for k in ('name', 'tier', 'col', 'solo')) or (first == 'slot' and not f['slot']): continue # (a text worked out while the game runs, or no grade)
        out.append('  %s:{%s}' % (m.group(1), ','.join('%s:%s' % (k, f[k].group(1)) for k in f if f[k])))
    if len(out) < least: die('only %d pieces read from %r' % (len(out), start))
    return start + '\n' + ',\n'.join(out) + '};'

if re.search(r'BAL_DEF\s*=\s*\{[^}]*datVein', SRC): die('datVein now has a balance number of its own: STUBS has 1')

GAME = [
  # colours, grades, numbers
  line('const css=n=>'), val('HIVE_COL'), cut('const C={ally:', '// Tier colors reuse'),
  line('const TIER_NAME='), line('const tierName='), line('const TIER_COLOR='), line('const CARD_TIER_COLOR='),
  line('const TIER_MULT='), line('const TIER_LADDER='), line('function veinLadder('), line('const TIER_ORDER_ALL='), line('const TIER_ORDER=Object'),
  line('const tierRank='), line('const TIER_TRADE_DAT='), line('function balDat('), line('let rand='), line('function rnd('), line('function dist('),
  cut('function parseCol(c){', 'function mixCol(', after='// time, not in tier steps'), val('ZONE_R'), val('BASE_R'), val('STOP_RICH'), val('CRACKED_T'),
  val('BAND_RIG_P'), val('RIG_SLOT_NAME'), val('GEAR_QL'), val('SQ_COL'), val('DRAIN_RING'), val('DRAIN_RED_TIER'), val('DF_FLICK'), val('SEAM_AT_MIN'), val('SEAM_AT_MAX'),
  # gear, blueprints, materials: names, pictures, tiles
  gear('const KITS={', 'kind', 25), gear('const RIG_GEAR={', 'slot', 12), line('const RIG_NO_POOL='), line('const kitIds='), line('const gearFor='), line('const sqKindName='),
  line('function gearName('), line('const PAT_PRINTS='), cut('const GFAB_RIG_P=', '// one print taken'),
  cut('const SETTLE_RES={', '// the sites:'), line('const settleIcon='), line('const MAT_VEIN='), cut('function matOffer(', 'const matChips='), line('const bandEsc='),
  cut('const TUR_IC={slot:', 'const HUB_IC='), cut('const SQ_BAN_SVG=', '// ---- Gear tiles'), cut('const GT_IDS=', 'const GT_UNI='), cut('const GT_UNI=', '// an empty Rig slot'),
  line('const gtSvg='), cut('function gearTile(', "// a blueprint's tile"), cut('function patTile(', 'const patTipNote='), line('const gearTipAttr='), line('const gearTc='),
  # what a vein holds
  line('const BAND_W='), line('const bandsOn='), line('const BAND_REACH='), line('function bandLadder('), line('const bandReach='), line('const REWARD_CARDS='),
  cut('function bandRoll(', '// FIELD DRAIN, the vein'), cut('const PAT_SPOTS=', 'function bandCard('), cut('function bandName(', '// each Stabilizer standing'),
  line('const drainZC='), line('const drainQl='), cut('function drainTake(', '// the Rig walks to'),
  # Stabilizers, hotspots, steering
  line('const HOTSPOTS_PER_VEIN='), cut('const VEIN_TAGS=', 'function mkHotspots('), cut('function mkHotspots(', "// A mission's vein can need"), line('function veinStabs('), line('function stabHold('),
  cut('const STEER_BIG=', '// The free hotspot nearest'), line('function veinAlive('),
  # the strike and the drill
  line('const STAB_WIDEN='), line('const METER_TURB='), line('const STRIP_W='), cut('function buildStrip(', '// v4: tier rank'), line('const OVER_T='), cut('function beginStrike(', '// Draws the drill meter panel'),
  # the dial
  line('const HUB_RIM='), cut('const ZD_ZOOM=', 'function zdDrawWorld('), line('let zdGI='), line('let zdBI='), cut('function zdFieldOf(', 'function zdFieldStep('), cut('function zdFieldStep(', '// '),
  cut('function zdDraw(', '// ---- the hub itself'), line('const HUB_CX='),
  # the vein panel
  cut('const HV_IC=', "try{hubS.veins="), cut('function hubVeinDone(', '// it opens by itself'),
  swap(cut('function hubVeinsSync(', '  // above the button, right edges'), 'Double-click to look at this vein', '') + '\n  placeVeins(pan)}',
  cut('function hullWarn(', 'function hubFrame('), cut('function zdZoneTip(', 'function zdHoverTile('),
  # the Rig's picture in the disc
  val('RIG_R'), val('RIG_H'), val('RIG_BAY'), val('RIG_HOV'), line('const RIG_SPR_X='), cut('const RC={G:', '// the same kit on a Stabilizer'),
  cut('function drawRigTower(', 'function domeAt('), cut('const SK_TILT=', '// The tower, modelled', after='// ---- the Stabilizer as a Core column'), cut('function ldRigCanvas(', '// ---- Loadout sets'),
  # the few sounds of the dial
  cut('function tone(', 'let noiseBuf='),
  'const sfx={' + '\n'.join(line('  %s(){tone(' % k) for k in ('click', 'win', 'resume', 'explode')) + '};',
]
hub = cut('const hubEl=document.createElement', 'const hubCss=')
hub = swap(hub, ' title="The Rig: double-click to find it"', '')
hub = re.sub(r'\n  <button type="button" class="rhFold".*?</button>', '', hub, count=1)
if 'rhFold' in hub: die('the hub\'s fold button was not found')
css = cut('const hubCss=', 'document.head.appendChild(hubCss)')
css = css[css.index('`') + 1:css.rindex('`')]
css = swap(css, ' url(icons/rig-hub.webp) 50% 0/116% auto no-repeat', '')
frame = cut('  // health ring and plate', '  // the buttons: each stands in') # (hubFrame's part that sets the ring and the plates)
ptr = cut("{const cv=document.getElementById('hubCv'),pos=", 'function setHubUI(')
wheel = [l for l in ptr.split('\n') if "'wheel'" in l]
if len(wheel) != 1: die('the dial\'s wheel listener was not found')
ptr = ptr.replace(wheel[0] + '\n', '') # (the wheel belongs to the page this one is shown in)
vb = cut("document.getElementById('hubVeinBtn').addEventListener", '// the fold arrow sits')
vp = cut("document.getElementById('hubVeins').addEventListener('click'", '// the Rig hub buttons that come back')
fit = line('const HUB_RIG_FIT=')
k = at('  --bg:#0b0e12;')
root = ':root{\n' + '\n'.join(LINES[k:next(i for i in range(k, k + 30) if LINES[i].startswith('}'))]) + '\n}'
tiles = cut('.gT{--z:56px', '.gT.e{') 
tips = cut('.curTip{', '.curTip span{') + '\n' + line('.curTip span{')

STUBS = r'''
// ---- stand-ins for the rest of the game (written in tools/build_dial.py) ----
const BOARD_FIELD=true,BOARD_FALT=true,BOARD_FDRAIN=true,HUB_UI=true,BOARD_ON=false,BOARD_DRAIN=false,STOP_SPLIT=0; // (the game's mining as it is set today)
const tutorial=null,tutorialMap=null,menuOpen=false,NEWART=true,TPAINT={},cam={x:0,y:0,z:1},BALV={datVein:1},RUN={mats:{}};
const localStorage={getItem:()=>null,setItem(){}}; // (the game's own settings on this site are never read or written)
const no=()=>{},nul=()=>null,nay=()=>false;
const tutPlain=nay,tutZd=nay,tutHold=nul,tutWait=nay,tutKeepYield=nay,tutDragLock=nay,tutNoRed=nay,msDr=nul,msSafe=nay,msNoStrike=nay,msStrikeOff=nay,msQNo=nay,msEv=no,msFixOffer=(v,o)=>o,
  wrOff=nay,scanTake=nul,fabUnlocked=()=>true,tierCards=()=>[],rigInPool=id=>!RIG_NO_POOL.has(id),rigOwned=nay,matSpecial=v=>v.spec||null,matAdd=(id,n)=>n,geodeGain=()=>true,nrl=nay,nrlTileArt=()=>'',
  note=no,msg=no,banner=no,bannerAt=no,floatText=no,burst=no,logAt=no,alertPush=no,stat=no,voxSay=no,shakeScreen=no,hitFlash=no,setBuild=no,updateBuildBar=no,updateMeterUI=no,hubVeinsAuto=no,dialRelease=no,hubDial=nul,
  drainFieldStep=no,dfAssign=no,zdRuptureStep=no,drawDomes=no,drawPdFx=no,terrainAt=nul,RIFT=1,heartPose=nul,laserSound=no,sndAt=(x,y,f)=>f(),collapseVein=v=>{v.collapsed=true},uiZ=()=>1;
const GT_SLOT_IC={},hullEdge=document.createElement('i'),mkS=()=>({t:0,dat:0,veins:[],stabs:[],stabShots:[],troops:[],harvesters:[],builders:[],enemies:[],sites:[],hvPast:[],mods:{},sqm:true,over:null,paused:false,activeVein:null,
  base:{x:-1e5,y:0,r:30,hp:450,maxHp:450,locked:false,legDep:1}});
let S=mkS(),ctx=null,hullHitT=0,USER=false;
// sound: only what the dial itself makes, and only while the visitor has the controls
let actx=null;function ensureAudio(){if(!USER)return null;if(!actx){try{actx=new (window.AudioContext||window.webkitAudioContext)()}catch(e){return null}}if(actx.state==='suspended')actx.resume();return actx}
let sndG=null;const sndOut=ac=>{if(!sndG){sndG=ac.createGain();sndG.gain.value=0.5;sndG.connect(ac.destination)}return {node:sndG,g:1}};
const hubS={veins:false};
'''

CSS = r"""
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg);color:var(--fg);font-family:var(--sans)}
html.clear{color-scheme:normal}html.clear,html.clear body{background:transparent}
#rigHub{right:auto;bottom:auto;left:0;top:0}
#hubHull{display:none!important} /* the Rig's health number is left out here: the ring around the dial already shows it */
#rigHub .rhHub{zoom:1;transform-origin:0 0;transition:none}
#rigHub .disc{cursor:pointer}
body:not(.user) #rigHub .disc canvas{touch-action:auto} /* (a finger scrolls the page round the frame until it has tapped the dial) */
#hubVeins{overflow:hidden;transform-origin:0 0;touch-action:auto}
body.watch *{pointer-events:none!important}
"""

DRIVER = r"""
// ---- the page round the dial, and the player who mines (written in tools/build_dial.py) ----
document.body.appendChild(hubEl);hubEl.hidden=false;
@VEINBTN@
@VEINPAN@
const $=id=>document.getElementById(id),Q=new URLSearchParams(location.search),WATCH=Q.has('watch'),ONCE=Q.has('once'),HUB=hubEl.firstChild,CV=$('hubCv'),
  RATE=2.5,        // the simulation runs the game's own rules this many times as fast, all of them alike; in the visitor's hands the strike and the drill run at the game's own speed
  BACK=20000,      // milliseconds without input before the simulated player goes on
  UNIT=120;        // the hub's own units across the dial with its ring, plates and vein button
if(WATCH)document.body.classList.add('watch');hubS.veins=Q.has('veins');CV.setAttribute('aria-label','The Rig hub dial, mining a vein');

// size: the dial fills the shorter side, and its canvas has one pixel for every pixel of the screen
let K=1,sized='';
function fit(){const w=innerWidth,h=innerHeight,r=devicePixelRatio||1,key=w+'|'+h+'|'+r;if(key===sized||!w||!h)return;sized=key;K=Math.min(w,h)/UNIT;
  HUB.style.transform=`translate(${w/2-92*K}px,${h/2-92*K}px) scale(${K})`;const n=Math.max(200,Math.min(2400,Math.round(97*K*r)));if(CV.width!==n)CV.width=CV.height=n}
// the vein panel: beside the dial where there is room, else over it, below its button. Nothing in it scrolls: the oldest drained veins leave the list when it gets too long
function placeVeins(pan){const w=innerWidth,h=innerHeight,W=pan.offsetWidth,H=pan.offsetHeight,side=w/2+58*K+6;let z=Math.max(0.85,Math.min(2.4,K/2.1)),x,y;
  const room=(w-6-side)/W,over=room<Math.min(z,1);if(!over)z=Math.min(z,room);y=over?h/2-30*K:Math.max(6,h/2-58*K);
  if(H*z>h-y-6&&S.hvPast.length>(S.activeVein?0:1)){S.hvPast.shift();return}
  z=Math.min(z,(h-y-6)/H,(w-12)/W);x=over?w-6-W*z:side;const t=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${z.toFixed(3)})`;
  if(pan._t!==t){pan._t=t;pan.style.cssText='left:0;top:0;transform:'+t}}

// the Rig's picture, as the hub draws it when no vein is under the Rig
{S.base.x=0;const c=ldRigCanvas([]);S.base.x=-1e5;const d=$('hubDisc');if(c){d.style.backgroundImage=`url(${c.toDataURL('image/png')})`;d.style.backgroundSize=HUB_RIG_FIT;d.style.backgroundPosition=HUB_RIG_POS}}
zdGearImg();zdPatImg();

// ---- one vein after another ----
const VEINS=[{band:'rim',spec:'coolant'},{band:'dense',pat:true},{band:'core',spec:'core'},{band:'core',contract:true}];
let nV=0,cur=null,ST='idle',tS=0,made=0; // (ST: idle, pre = surveying, mine = locked on, end = ?once is over)
function newVein(){const q=VEINS[nV++%VEINS.length],pats=kitIds().filter(id=>KITS[id].tier==='Epic'&&gtIdx(id)>=0),
    site={x:0,y:0,band:q.band,pattern:q.pat?pats[Math.floor(Math.random()*pats.length)]:null},
    v=cur={x:0,y:0,r:ZONE_R,richness:rnd(...STOP_RICH[q.band]),drillProg:0,done:false,contract:!!q.contract,band:q.band,site,spec:q.spec,mine:{x:0,y:0,found:true},crackedT:0,seen:true,surveyed:false,collapsed:false};
  // the player waits for a wide triangle: hotspots whose own drift brings each far out, well apart, when its Stabilizer lands
  v.at=v.contract?[0.8,1.8,2.8]:[1.6,3.8,6];v.lock=v.contract?4:9;const t0=S.t;
  let best=null,bs=-9;for(let i=0;i<2500&&bs<1.5;i++){v.hot=mkHotspots(v);const P=v.at.map((t,j)=>{S.t=t0+t;updateHotspots(v);return {x:v.hot[j].x/v.r,y:v.hot[j].y/v.r}});
    const sc=Math.min(...P.map((p,j)=>{const o=P[(j+1)%3],d=Math.hypot(p.x,p.y);return Math.hypot(p.x-o.x,p.y-o.y)-(d>1.06||d<0.8?1:0)}));if(sc>bs){bs=sc;best=v.hot}}
  v.hot=best;
  S.t=t0;updateHotspots(v);S.veins=[v];S.base.x=0;S.base.y=0;ST='pre';tS=0}
function pin(v,h){const st={x:h.x,y:h.y,hp:STAB_HP,maxHp:STAB_HP,kind:'stabilizer',r:12,built:true,vein:v,hot:h};h.stab=st;S.stabs.push(st);v.surveyed=true;S._preV=v}
function lockOn(v){S.base.locked=true;S.activeVein=v;v.drillProg=0;v.startT=S.t;beginStrike(v);ST='mine';tS=0;bot.t=0;bot.next=0;bot.wait=2+Math.random()*1.2}
function vEnd(){const v=cur;if(!v.done&&v.meter&&v.drillProg>=v.richness){v.done=true;const m=v.meter; // (what the game does with a vein that is banked or drained to its end)
    if(v.contract){m.zd.zs.forEach(z=>{if(!z.q.red)zdDrainTake(v,z,'end')});sfx.win()}else{zdDrainPay(v,m);hubVeinDone(v,m)}}
  S.base.locked=false;S.activeVein=null;S.stabs=[];S.veins=[];S.base.x=-1e5;S.hvPast=S.hvPast.slice(-4);cur=null;made++;tS=0;ST=ONCE?'end':'idle'}
function step(dt){S.t+=dt;tS+=dt;const v=cur,B=S.base;
  if(ST==='idle'||ST==='end'){B.hp=Math.min(B.maxHp,B.hp+B.maxHp*dt/5);if(ST==='idle'&&tS>=(made?5:3))newVein();return} // (between veins the Rig is mended)
  updateHotspots(v);
  if(ST==='pre'){v.at.forEach((t,i)=>{if(tS>=t&&!v.hot[i].stab)pin(v,v.hot[i])});zdPreStep(v,dt);if(tS>=v.lock)lockOn(v);return}
  if(!USER)bot.play(v,v.meter,dt);
  if(v.meter)updateMeter(v,dt);
  if(!v.meter||v.drillProg>=v.richness||B.hp<=0)vEnd()}

// ---- the simulated player: it uses the same press, release, queue and bank the visitor's hand does ----
const bot={t:0,next:0,wait:2,tgt:null,redT:0,
  clear(){const m=S.activeVein&&S.activeVein.meter,D=m&&m.zd;if(!D)return;D.drag=false;D.qDown=null;D.qHold=null;if(m.phase==='strike'&&D.phase==='aim2'){D.phase='aim1';D.u=0}},
  covered(D,p){return D.zs.some(z=>z.q.red&&Math.hypot(p.x-z.x,p.y-z.y)<z.r+0.02)},
  worth(v,z){if(z.q.liv)return z.q.liv*1.2;const b=v.offer&&v.offer[z.q.slot];return 1+0.5*TIER_ORDER.indexOf(z.q.tier)+(b&&b.k==='pat'?1:0)},
  pick(v,D,from,skip){let best=null,bs=-1e9;D.zs.forEach(z=>{if(z.q.red||z.gone||skip.includes(z)||!zdReach(v,z))return;const p=zdFreeAim(D,z);if(this.covered(D,p))return;
    const s=this.worth(v,z)+(z.d||0)*2-1.6*Math.hypot(z.x-from.x,z.y-from.y)-(zdQueueRed(D,from,p)?1.5:0);if(s>bs){bs=s;best=z}});return best},
  play(v,m,dt){if(!m)return;const D=m.zd;this.t+=dt;
    if(m.phase==='strike'){
      if(D.phase==='aim1'){if(this.t<this.wait)return;let z=this.tgt;if(!z||!D.zs.includes(z)){z=this.tgt=this.pick(v,D,{x:0,y:0},[])||D.zs.find(q=>!q.q.red)}if(!z)return;
        const a=Math.atan2(z.y,z.x),d=Math.atan2(Math.sin(a-D.ang),Math.cos(a-D.ang));if(d>=0&&d<0.06)zdPress(v)}
      else{const p=zdRay(D,D.u),z=this.tgt;if(z&&Math.hypot(p.x-z.x,p.y-z.y)<z.r*0.45&&!this.covered(D,p)){this.tgt=null;this.t=0;this.next=1.5;zdRelease()}}
      return}
    if(m.phase!=='drill')return;
    this.redT=m.inRed?this.redT+dt:0;if(this.t<this.next)return;this.next=this.t+0.9;
    const L=D.queue,at={x:D.n.x,y:D.n.y},bad=z=>this.covered(D,zdFreeAim(D,z));
    if(L.length&&(bad(L[0])||this.redT>2.5)){const c=L[0];D.queue=L.filter(z=>z!==c&&!bad(z));if(!D.queue.length){const n=this.pick(v,D,at,[c]);if(n)D.queue=[n]}}
    else if(L.length<3){const n=this.pick(v,D,L.length?L[L.length-1]:at,L);if(n)zdQueueShift(D,n.x,n.y)}
    if(!D.queue.length||this.redT>5||this.t>150||this.t>118&&!D.on)zdBank()}};

// ---- the visitor: a click on the dial takes the controls, and without input the simulated player goes on ----
let lastIn=0,held=0;
function take(){lastIn=performance.now();if(USER)return;bot.clear();USER=true;document.body.classList.add('user');try{focus()}catch(e){}if(ST==='end')ST='idle'}
function give(){USER=false;document.body.classList.remove('user');bot.clear();bot.t=Math.min(bot.t,60);bot.next=0;bot.tgt=null;const m=S.activeVein&&S.activeVein.meter;if(m&&m.zd)m.zd.view=null;if(m&&m.phase==='strike')bot.t=0}
if(!WATCH){const onDisc=e=>e.target.closest&&e.target.closest('#hubDisc'),stop=e=>e.stopImmediatePropagation();
  addEventListener('pointerdown',e=>{if(!onDisc(e))return;if(!USER){if(e.pointerType==='touch')return stop(e);take()}held++;lastIn=performance.now()},true);
  addEventListener('click',e=>{if(onDisc(e)&&!USER)take()},true); // (a finger: the tap takes over, the next touch steers)
  addEventListener('pointermove',e=>{if(USER&&(held||onDisc(e)))lastIn=performance.now();tipMove(e);if(!USER&&onDisc(e))stop(e)},true);
  ['pointerup','pointercancel'].forEach(k=>addEventListener(k,e=>{held=0;if(!USER&&onDisc(e))stop(e)},true));
  addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;const k=e.key.toLowerCase();if(k==='shift')tipMore(true);if(k!=='f'&&k!=='b')return;take();if(e.repeat)return;if(k==='b')zdBank();else if(strikeReady())doStrike()});
  addEventListener('keyup',e=>{if(e.key==='Shift')tipMore(false);if(!USER)stop(e)},true);
  addEventListener('blur',()=>tipMore(false));document.addEventListener('pointerleave',()=>tipMove(null))}
@POINTER@

// what a reward is, under the pointer: the game's own words. (The game's panel does far more than this, so this small one stands in for it.)
const tip=document.createElement('div');tip.className='curTip';tip.hidden=true;document.body.appendChild(tip);let tEl=null,tMore=false,tK='';
function tipMove(e){const el=!e||e.pointerType==='touch'||!e.target.closest?null:e.target===CV?zdDialTile(e.clientX,e.clientY):e.target.closest('.hvT');tEl=el;tipDraw();if(!el)return;
  const w=tip.offsetWidth,h=tip.offsetHeight;let x=e.clientX+14,y=e.clientY+16;if(x+w>innerWidth-8)x=e.clientX-w-10;if(y+h>innerHeight-8)y=e.clientY-h-12;tip.style.left=Math.max(4,x)+'px';tip.style.top=Math.max(4,y)+'px'}
function tipMore(on){tMore=on;tipDraw()}
function tipDraw(){if(!tEl){tip.hidden=true;return}const D=tEl.dataset;let n=D.tn,s=D.tt,t=D.tip,c=tEl.style.getPropertyValue('--tc');
  if(D.gi){const P=D.gr?RIG_GEAR[D.gi]:KITS[D.gi];n=P.name;s=tierName(P.tier)+' · '+(D.gr?'Rig gear · '+RIG_SLOT_NAME[P.slot]:gearFor(P));t=P.solo;c=TIER_COLOR[P.tier]||P.col}
  const hint='<span class="tipMore">Hold Shift for more info</span>',all=`<span><i>${s}</i>${t?' · '+t:''}</span>`,h=`<b>${n}</b>`+(tMore||!D.gs&&all.replace(/<[^>]*>/g,'').length<=90?all:hint);
  tip.style.setProperty('--tc',c);if(tK!==h){tK=h;tip.innerHTML=h}tip.hidden=false}

// ---- every frame ----
function paint(){fit();const v=S.activeVein,m=v&&v.meter,dial=!!(m&&m.zd&&S.base.locked&&!v.done),hub=HUB,pv=dial?null:zdHubPre(),dv=dial||!!pv;
  hullWarn(hub,true);if(CV.hidden===dv)CV.hidden=!dv;if(dial)zdDraw(CV,v,m);else if(pv)zdDraw(CV,pv,pv._zdPre);
@FRAME@
  hubVeinsSync(false)}
function run(sim){for(let left=sim;left>1e-6;left-=1/60)step(Math.min(left,1/60))}
let last=0;function loop(now){requestAnimationFrame(loop);const dt=Math.min(0.1,Math.max(0,(now-last)/1000));last=now;if(USER&&!held&&now-lastIn>BACK)give();run(dt*(USER&&ST==='mine'?1:RATE));paint()}
requestAnimationFrame(t=>{last=t;loop(t)});
"""

for k, x in (('@VEINBTN@', vb), ('@VEINPAN@', vp), ('@POINTER@', ptr), ('@FRAME@', frame)): DRIVER = swap(DRIVER, k, x)
page = '\n'.join([
  '<!DOCTYPE html>', '<!-- Built by tools/build_dial.py out of datascraper.html. Do not edit this file: change the script, then build again. -->',
  '<html lang="en"><head><meta charset="utf-8"><title>The Rig hub dial</title><meta name="viewport" content="width=device-width,initial-scale=1">',
  '<style>', root, tips, tiles, css.replace('\\`', '`'), CSS, '</style>',
  "<script>if(new URLSearchParams(location.search).get('bg')==='none')document.documentElement.className='clear'</script></head><body><script>", '(()=>{',
  STUBS, '// ==== cut from datascraper.html ====', '\n'.join(GAME), fit, hub, DRIVER, '})()', '</script></body></html>', ''])
out = os.path.join(ROOT, 'dial.html')
io.open(out, 'w', encoding='utf-8', newline='\n').write(page)
print('dial.html: %d KB' % (len(page.encode('utf-8')) // 1024))
