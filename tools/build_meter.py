#!/usr/bin/env python3
"""Builds meter.html: the game's OLD mining meter (the drill console) with the steering pad to its right, drilling one vein after
another by itself, for use in an iframe. Only the drilling is shown: surveying and the strike run unseen, in no time. It is the "before" to dial.html, which shows how mining works today.

The old console is not drawn again here. Its code, page elements and styles are cut out of datascraper.html as it was at commit
63b33da (8 December 2026, the last finished form of the console before the Rig hub's dial), read from git history:

    python tools/build_meter.py

Every cut is found by its text. If a text is not in the old game exactly once, the build stops and says which one.
What is written here by hand: the stand-ins for the rest of the game (STUBS), the fit to the frame (CSS) and the simulated player
(DRIVER). The page behind the console is see-through, and console and pad fill the frame to its edges: see fit() for the two layouts and their
sizes. Options on the address: ?bg=dark (the game's dark page colour), ?once (stop after one vein), ?watch (ignore input).

One picture is loaded, icons/gear-tiles.webp, as it is today: rows were added below the old ones since, the old tiles are unchanged."""
import io, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHA = '63b33da'

def die(why): sys.exit('build_meter.py: ' + why + '. meter.html was not written.')
try: SRC = subprocess.run(['git', 'show', SHA + ':datascraper.html'], cwd=ROOT, stdout=subprocess.PIPE, check=True).stdout.decode('utf-8').replace('\r\n', '\n')
except (OSError, subprocess.CalledProcessError) as e: die('git could not read the old game (%s)' % e)
LINES = SRC.split('\n')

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

# ---- the gear lists: only what the console can show of a piece (its name, grade, colour, who wears it, what it does) ----
STR = r"'(?:[^'\\]|\\.)*'"
def gear(start, first, least):
    a = at(start); out = []
    for l in LINES[a + 1:a + 200]:
        if re.match(r'\s*\}', l): break
        m = re.match(r"\s*(\w+):\{(.*)$", l)
        if not m: continue
        f = {k: re.search(r"(?:^|,)" + k + r":(" + STR + ")", m.group(2)) for k in (first, 'name', 'tier', 'col', 'solo')}
        if not all(f[k] for k in ('name', 'tier', 'col', 'solo')) or (first == 'slot' and not f['slot']): continue # (a text worked out while the game runs, or no grade)
        out.append('  %s:{%s}' % (m.group(1), ','.join('%s:%s' % (k, f[k].group(1)) for k in f if f[k])))
        if l.rstrip().endswith('}};'): break
    if len(out) < least: die('only %d pieces read from %r' % (len(out), start))
    return start + '\n' + ',\n'.join(out) + '};'

tile = cut('function gearTile(', "// what the hover panel needs")
tile = swap(tile, 'rows=Math.ceil(GT_IDS.length/GT_N)', 'rows=9') # (the picture has more rows today; see the top of this file)

GAME = [
  # colours, grades, numbers
  cut('{const P=HTMLElement.prototype, def=', '// ---------- constants'), line('const css=n=>'), val('HIVE_COL'), cut('const C={ally:', '// Tier colors reuse'),
  line('const TIER_NAME='), line('const tierName='), line('const TIER_COLOR='), line('const CARD_TIER_COLOR='),
  line('const TIER_LADDER='), line('function veinLadder('), line('const TIER_ORDER_ALL='), line('const TIER_TRADE_DAT='), line('let rand='), line('function rnd('), line('function dist('),
  line('const ZONE_R='), val('STOP_RICH'), line('const DRILL_RATE='), line('const RIPEN_DWELL='), line('function ripeStart('),
  cut('function ripeIdx(', '// The tier a vein would pay right now'), line('function currentTier('),
  # gear: names, pictures, tiles
  gear('const KITS={', 'kind', 35), gear('const RIG_GEAR={', 'slot', 15), 'const FABS={\n' + line("  grenadier:{name:") + '\n' + line("  rocket:{name:") + '\n};',
  line('const RIG_SLOT_NAME='), val('BAND_RIG_P'), val('GEAR_QL'), val('SQ_COL'), line('const sqKindName='), line('const gearFor='), line('function gearName('),
  cut('const SQ_BAN_SVG=', '// ---- Gear tiles'), cut('const GT_IDS=', '// a tile: id is'), tile,
  # what a vein holds: the three bands
  cut('const BAND_W=', '// v4: each rung of the ladder lasts'),
  # Stabilizers, hotspots, steering
  line('const HOTSPOTS_PER_VEIN='), cut('const VEIN_TAGS=', '// every surveyed vein'), line('function surveyedVeins('), cut('function mkHotspots(', '// The free hotspot nearest'), cut('function pinStabAt(', 'function makeRig('),
  line('function veinAlive('), line('const WAVE_STRAIN_SHARE='), line('function strainedStab('), cut('let stabTargetsT=', 'function drawStabilizer('),
  # the strike, the needle, the bands, the groove, the red, the overdrill
  cut('const STRIP_W=', '// v4: the vein survey panel', most=900), cut('function collapseVein(', 'function updateVeinLife('),
  # the drill's own two lines of the game's update(): how fast a vein drains, and what happens when it is tapped out
  'function drain(v,dt){\n' + line('    const hp0=v.drillProg;v.drillProg+=') + '\n}',
  'function tapped(v){\n' + line('    if(v.drillProg>=v.richness&&!v.contract&&v.meter){const m=v.meter;') + '\n}',
  'function stabGone(st){ // (a Stabilizer that is lost while leaned on jerks the needle)\n' + line("    {const m=st.vein&&st.vein.meter;if(m&&m.phase==='drill'&&(st.lastStrain||0)>0.1)") + '\n}',
  # the console and the steering pad
  cut('function fmtT(', "document.getElementById('dmBands').addEventListener"), line("document.getElementById('dmBank').onclick="),
  # its sounds
  cut('function tone(', 'let noiseBuf='),
  'const sfx={' + '\n'.join(line('  %s(){tone(' % k) for k in ('click', 'build', 'win', 'resume', 'wave', 'explode')) + '};',
]

# ---- the console's elements ----
HTML = cut('<div class="drillMeter" id="drillMeter"', '<div class="drillIdle" id="drillIdle"')

# ---- its styles: those of a desktop window with the centred console, whatever the size of the frame ----
k = at('  --bg:#0b0e12;')
root = ':root{\n' + '\n'.join(LINES[k:next(i for i in range(k, k + 30) if LINES[i].startswith('}'))]) + '\n}'
css = cut('.drillMeter{position:absolute;left:50%', 'body:has(#tutPanel:not([hidden]))')
css = swap(css, '@media (min-width:721px) and (min-height:501px){', '@media all{')
css = swap(css, '@media (max-width:720px){.drillMeter.steering{width:min(680px,calc(calc(100vw / var(--uiz,1)) - 32px));transform:translateX(-50%)}#dmPad{left:-1px;bottom:calc(100% + 8px)}}\n', '')
css = swap(css, '@media (max-width:720px),(max-height:500px){.drillMeter{bottom:calc(84px + env(safe-area-inset-bottom,0px))}}\n', '')
# a narrow frame: the head on two lines, as in the game's narrow console in the corner of the screen
slim = [line('  body:not(.hudB) .drillMeter .dmHead{'), line('  body:not(.hudB) .drillMeter .dmHeadR{'), line('  body:not(.hudB) .drillMeter #dmYield{')]
slim = '\n'.join(slim).replace('body:not(.hudB)', 'body.slim')
tiles = swap(cut('.gT{--z:56px', '.gT.e{'), 'background-size:800% 500%', 'background-size:800% 900%')

STUBS = r'''
// ---- stand-ins for the rest of the game (written in tools/build_meter.py) ----
const BOARD_ON=false,BOARD_DRAIN=false,STOP_SPLIT=0,debugNoFog=false,tutorial=null,menuOpen=false,cam={x:0,y:0,z:1}; // (the mining tests of the debug bar are off, as they were for players)
let tutorialMap=false; // (true on a vein that drills by the older rules, as the game's lessons still did: see VEINS)
const innerWidth=1280,innerHeight=800; // (for the game's code only: it lays the console out as in a desktop window, and the page scales that to the frame)
const no=()=>{},nay=()=>false,nul=()=>null;
const tutHold=nul,tutWait=nay,tutKeepYield=nay,drillCorner=nay,fabUnlocked=k=>k!=='artillery',tierCards=()=>[],rigOwned=nay,ltReaches=nay,mkCracks=()=>[],
  note=no,floatText=no,burst=no,bannerAt=no,stat=no,voxSay=no,voxHear=no,shakeScreen=no,hitFlash=no,setBuild=no,updateBuildBar=no,seamHulks=no,spawnVeinWave=no,rigGain=no,gearGain=no,hudClearSync={px:''},sndAt=(x,y,f)=>f();
let said='';const msg=no,banner=t=>{said=t}; // (the last thing the game would have announced)
const S={t:0,dat:0,veins:[],stabs:[],enemies:[],troops:[],harvesters:[],builders:[],mods:{drillRateMult:1},sqm:true,throttleMul:1,over:null,paused:false,activeVein:null,base:{x:0,y:0,hp:450,maxHp:450,locked:false}};
let USER=false,K=1,unseen=false;const uiZ=()=>K; // (K: how many times larger than in the game's own units the console is drawn)
// sound: only what the console itself makes, and only while the visitor has the controls
let actx=null;function ensureAudio(){if(!USER||unseen)return null;if(!actx){try{actx=new (window.AudioContext||window.webkitAudioContext)()}catch(e){return null}}if(actx.state==='suspended')actx.resume();return actx}
let sndG=null;const sndOut=ac=>{if(!sndG){sndG=ac.createGain();sndG.gain.value=0.5;sndG.connect(ac.destination)}return {node:sndG,g:1}};
'''

CSS = r"""
html,body{margin:0;height:100%;overflow:hidden;background:transparent;color:var(--fg);font-family:var(--sans);font-size:13px;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}
:root{color-scheme:normal}html.dark,html.dark body{background:var(--bg)}
button{touch-action:manipulation}
#stage{position:absolute;left:0;top:0;transform-origin:0 0}
/* the console is as tall as at its tallest (with the bank and overdrill buttons) all the time, so nothing moves and the frame fits */
.drillMeter,.drillMeter.steering{left:0;top:0;bottom:auto;transform:none;width:var(--cw);height:var(--ch);box-sizing:border-box;display:flex;flex-direction:column}
.drillMeter[hidden]{display:none}.dmBody{flex:none}.dmFoot{flex:1}#dmStrike{display:none}
.dmHead{flex:none;height:16px}#dmTitle{line-height:16px;height:16px}body.slim .dmHead{height:31px}body.slim #dmTitle{line-height:15px;height:15px;white-space:nowrap} /* (the warning sign is taller than the letters) */
/* nothing sticks out of the frame: no drop shadows, and the warnings glow inwards */
.drillMeter,#dmPad{box-shadow:none}
.drillMeter.seam:not(.alarm):not(.drift){box-shadow:inset 0 0 0 1px rgba(111,240,255,.5),inset 0 0 18px rgba(111,240,255,.3)}
@keyframes meterDrift{50%{box-shadow:inset 0 0 0 2px rgba(255,179,60,.6),inset 0 0 22px rgba(255,179,60,.35)}}
@keyframes meterAlarm{50%{box-shadow:inset 0 0 0 2px rgba(255,92,77,.65),inset 0 0 26px rgba(255,92,77,.45)}}
@media (prefers-reduced-motion:reduce){.drillMeter.alarm{box-shadow:inset 0 0 0 2px rgba(255,92,77,.65)}}
body.slim .dmRow .dmStab .sState{font-size:9px;letter-spacing:0} /* (so that TARGETED fits its small card) */
body.stack #dmPad{left:50%;transform:translateX(-50%);bottom:auto;top:calc(100% + 8px);width:260px;height:260px}
body:not(.user) #dmPad{touch-action:auto;cursor:pointer} /* (a finger scrolls the page round the frame until it has tapped the console) */
#stage.held{pointer-events:none}#stage.held .drillMeter{animation:none}
body.watch *{pointer-events:none!important}
"""

DRIVER = r"""
// ---- the page round the console, and the player who drills (written in tools/build_meter.py) ----
const $=id=>document.getElementById(id),Q=new URLSearchParams(location.search),WATCH=Q.has('watch'),ONCE=Q.has('once'),STAGE=$('stage'),EL=$('drillMeter'),PAD=$('dmPad'),
  RATE=2.5,        // the simulation runs the game's own rules this many times as fast, all of them alike; in the visitor's hands the drill runs at the game's own speed
  BACK=20000,      // milliseconds without input before the simulated player goes on
  HOLD=2.4;        // seconds the finished console stays up (in the game it closes at once)
if(WATCH)document.body.classList.add('watch');

// size, in the game's own units: console and pad side by side, or in a frame less than 1.2 times as wide as high the pad under a narrower console.
// The pair fills the frame; a frame of the pair's own shape that is a fraction of a pixel off is filled too (hence the two scales).
const WIDE={cw:680,ch:160,w:847,h:160},TALL={cw:400,ch:172,w:400,h:439};
let sized='';
function fit(){const w=document.documentElement.clientWidth,h=document.documentElement.clientHeight,key=w+'|'+h;if(key===sized||!w||!h)return;sized=key;
  const stack=w/h<1.2,L=stack?TALL:WIDE,cl=document.body.classList;cl.toggle('stack',stack);cl.toggle('slim',stack);
  let kx=w/L.w,ky=h/L.h;K=Math.min(kx,ky);if(Math.max(kx,ky)/K>1.015)kx=ky=K;
  STAGE.style.width=L.w+'px';STAGE.style.height=L.h+'px';STAGE.style.transform=`translate(${(w-L.w*kx)/2}px,${(h-L.h*ky)/2}px) scale(${kx},${ky})`;
  STAGE.style.setProperty('--cw',L.cw+'px');STAGE.style.setProperty('--ch',L.ch+'px')}

// ---- one vein after another ----
// Veins paid by their three bands since 3 December; there the console has no groove and no overdrill. The older rules, with both, were still in this
// version for the game's lessons (old:true is one of those). lose: a Stabilizer is lost partway.
const VEINS=[{band:'dense',red:true},{band:'dense',old:true},{band:'core',red:true,lose:0.42},{band:'rim'}];
let nV=0,cur=null,ST='idle',tS=0,made=0,olds=0; // (ST: idle, pre = surveying (unseen), mine = locked on, held = the finished console is still up, end = ?once is over)
function newVein(){const q=VEINS[nV++%VEINS.length];tutorialMap=!!q.old;
  const v=cur={x:0,y:0,r:ZONE_R,richness:Math.round(rnd(...STOP_RICH[q.band])),drillProg:0,done:false,contract:false,band:q.band,mine:{x:0,y:0,found:true},site:{},crackedT:0,seen:true,surveyed:false,collapsed:false,q,overs:q.old&&olds++%2===0};
  v.ripeT=q.old?ripeStart(1)+4:ripePeakT(v);v.at=[0.4,3.2,6];v.lock=9.5;const t0=S.t;
  // the player waits for a wide triangle: hotspots whose own drift brings each far out, well apart, when its Stabilizer lands
  let best=null,bs=-9;for(let i=0;i<1500&&bs<1.45;i++){v.hot=mkHotspots(v);const P=v.at.map((t,j)=>{S.t=t0+t;updateHotspots(v);return {x:v.hot[j].x/v.r,y:v.hot[j].y/v.r}}),xs=P.map(p=>p.x);
    const sc=Math.min(...P.map((p,j)=>{const o=P[(j+1)%3];return Math.hypot(p.x-o.x,p.y-o.y)}))-(Math.min(Math.max(...xs),-Math.min(...xs))<0.6?1:0);if(sc>bs){bs=sc;best=v.hot}}
  v.hot=best;S.t=t0;updateHotspots(v);S.veins=[v];S.stabs=[];S.enemies=[];ST='pre';tS=0}
function pin(v,h){pinStabAt(v,h);v.surveyed=true;sfx.build()}
function lockOn(v){S.base.locked=true;S.activeVein=v;v.lockIdx=ripeIdx(v);v.lockUnstable=0;v.startT=S.t;v.atkT=S.t+rnd(9,14);
  for(let i=0;i<80;i++){beginStrike(v);bot.aim=bot.choose(v,v.meter);if(!v.q.red||bot.nearRed(v.meter,bot.aim))break} // (on some veins the player drills a band with a red patch in reach)
  sfx.wave();ST='mine';tS=0;bot.t=0;bot.next=0;bot.mode='hold';bot.wait=rnd(2.6,4.2)}
// the end of a vein: the game's own words for it, on the console, which stays up a moment
function finish(v,broke){ST='held';tS=0;STAGE.classList.add('held');EL.hidden=false;let a,b;
  if(broke){a='Vein ruptured!';b=broke}
  else{updateMeterUI();if(v.meter.strip.bands)bandPay(v,v.meter);else{said=`Vein drained at ${tierName(currentTier(v))} grade.`;sfx.win()}const i=said.indexOf('. ');a=i<0?said:said.slice(0,i+1);b=i<0?'':said.slice(i+2);EL.classList.remove('drift','alarm')}
  const T=$('dmTitle'),N=$('dmHint');T._tc=a;T._sc=broke?C.enemy:'';N._tc=b;$('dmProgTxt')._tc=broke?'':'100%';
  if(!broke)$('dmYield')._tc=$('dmYield').textContent.split(' · ').slice(-2).join(' · ')}
function close(){STAGE.classList.remove('held');if(cur)cur.done=true;S.base.locked=false;S.activeVein=null;S.stabs=[];S.enemies=[];S.veins=[];cur=null;made++;tS=0;S.base.hp=S.base.maxHp;ST='idle'}
// the page shows only the drilling: the survey and the strike are played by the simulated player in one go, up to the hit
function start(){unseen=true;do{if(cur)close();newVein();for(let n=0;n<3000&&(ST==='pre'||ST==='mine'&&cur.meter.phase==='strike');n++)step(1/60)}while(ST!=='mine'||cur.meter.phase==='strike');unseen=false;sfx.resume()}
function step(dt){S.t+=dt;tS+=dt;const v=cur;
  if(ST==='end'||ST==='held')return;
  if(ST==='idle'){start();return}
  updateHotspots(v);bandReveal(v);
  if(ST==='pre'){if(holdsAtPeak(v))v.ripeT=Math.min(v.ripeT+dt,ripePeakT(v));v.at.forEach((t,i)=>{if(tS>=t&&!v.hot[i].stab)pin(v,v.hot[i])});if(tS>=v.lock)lockOn(v);return}
  if(!USER||unseen)bot.play(v,v.meter,dt);
  const hp=S.base.hp;updateMeter(v,dt);if(!v.meter){const d=hp-S.base.hp;finish(v,`The Rig took ${d} damage.`);return} // (the red won)
  if(v.meter.phase==='drill'){drain(v,dt);attack(v,dt)}
  tapped(v);if(v.drillProg>=v.richness&&(v.meter.over==='bank'||v.meter.over==='won'))finish(v)}
// There is no map here, so no enemies: this is what they do to the Stabilizers. They go for the one that is leaned on, and the repair drones mend it after.
function attack(v,dt){const lose=v.q.lose&&!v.lost&&v.drillProg>v.q.lose*v.richness;
  if(!v.foe&&(S.t>=v.atkT||lose)){const L=veinStabs(v),st=strainedStab(v)||L[Math.floor(Math.random()*L.length)];if(st){v.foe={hp:1,focusStab:st,t:lose?6:rnd(4,7),dps:lose?st.hp/4:rnd(9,16),kill:lose};if(lose)v.lost=true;S.enemies=[v.foe]}}
  const f=v.foe;if(f){const st=f.focusStab;f.t-=dt;st.hp-=f.dps*dt;st.hitT=S.t;if(!f.kill&&!USER)st.hp=Math.max(25,st.hp);
    if(st.hp<=0){st.hp=0;stabGone(st);st.hot.stab=null;v.freeT=S.t;S.stabs=S.stabs.filter(s=>s!==st)}
    if(f.t<=0||st.hp<=0){v.foe=null;S.enemies=[];v.atkT=S.t+rnd(10,18)}}
  S.stabs.forEach(st=>{if(S.t-(st.hitT??-9)>3)st.hp=Math.min(st.maxHp,st.hp+8*dt)});
  if(S.stabs.length<3&&S.t-v.freeT>8){const h=v.hot.find(h=>!h.stab);if(h&&(S.t-v.freeT>20||Math.hypot(h.x-v.x,h.y-v.y)>0.8*v.r&&S.stabs.every(s=>dist(s,h)>1.1*v.r)))pin(v,h)}}

// ---- the simulated player: it strikes, drags the weight, banks and overdrills through what the visitor's hand uses ----
const bot={t:0,next:0,wait:3,aim:null,goal:0,mode:'hold',until:0,redT:0,gap:0,
  mid:q=>(q.a+q.b)/2,
  nearRed(m,b){return !!b&&m.strip.segs.some(q=>q.red&&Math.abs(this.mid(q)-this.mid(b))<ZOOM_HALF*0.75)},
  choose(v,m){const w=q=>(q.jackpot?-9:TIER_ORDER_ALL.indexOf(q.tier))+Math.random()*2.4,L=m.strip.segs.filter(q=>!q.red&&this.mid(q)>0.12&&this.mid(q)<0.88);return L.map(q=>[w(q)+(v.q.red&&this.nearRed(m,q)?3:0),q]).sort((a,b)=>b[0]-a[0]).map(x=>x[1])[0]||null},
  // where along the zoomed view (-1 to 1) the band being pulled is: the piece of it nearest the needle
  band(v,m){const L=m.strip.segs.filter(q=>!q.red&&(m.strip.bands?(m.yieldSlot>=0?q.slot===m.yieldSlot:q.slot!=null):tierRank(q.tier)>=tierRank(m.yieldTier))).map(q=>(this.mid(q)-m.anchor)/ZOOM_HALF).filter(x=>Math.abs(x)<0.8);
    return L.length?L.sort((a,b)=>Math.abs(a-m.x)-Math.abs(b-m.x))[0]:0},
  play(v,m,dt){this.t+=dt;if(!m)return;
    if(m.phase==='strike'){const b=this.aim;if(this.t<this.wait)return;if(!b||this.t>14){if(!stripAt(m.strip,m.p).red)doStrike();return}if(Math.abs(m.p-this.mid(b))<Math.min(0.012,(b.b-b.a)*0.4))doStrike();return}
    if(m.phase!=='drill')return;
    if(m.over==='offer'){this.offT=(this.offT||0)+dt;if(this.offT>4){this.offT=0;overdrillChoice(v.overs)}return}
    this.redT=m.inRed?this.redT+dt:0;this.think(v,m);this.hand(v,m,dt)},
  think(v,m){const home=this.band(v,m);
    if(m.over==='run'){this.goal=Math.abs(home)<0.3?home:0;return}
    if(this.redT>1.1||m.redT>1.8){this.mode='back';this.until=S.t+4} // (out of the red, past where it was if need be)
    if(m.seam&&m.seam.age>1.2&&this.mode!=='back')this.mode='groove';
    if(this.mode==='groove'){const s=m.seam;if(!s){this.mode='hold';this.until=S.t+rnd(6,10)}else this.goal=s.x-Math.sign(s.rx||1)*s.hw*0.5;return}
    if(S.t>=this.until){if(this.mode==='hold'&&this.gap>0&&Math.random()<0.75){const r=m.strip.segs.filter(q=>q.red).map(q=>(this.mid(q)-m.anchor)/ZOOM_HALF).filter(x=>Math.abs(x)<0.9)[0];
          this.mode='stray';this.until=S.t+rnd(4,6);const near=r!=null&&(v.reds||0)<2&&Math.random()<0.7;if(near)v.reds=(v.reds||0)+1;this.off=near?r:home+(Math.random()<0.5?-1:1)*rnd(0.2,0.45)}
        else{this.mode='hold';this.until=S.t+rnd(7,12);this.gap=1;this.off=rnd(-0.04,0.04)}}
    this.goal=this.mode==='stray'?this.off:this.mode==='back'?home+(home-m.x)*0.4:home+(this.off||0)},
  hand(v,m,dt){if(!m.w)return;const sh=steerShape(v);if(sh.cs.length<3)return;const s=Math.max(-1,Math.min(1,this.goal/Math.max(0.1,sh.reach*STEER_MAX))),L=sh.cs.slice().sort((a,b)=>a.x-b.x),c=s>0?L[2]:L[0],
      p=clampToShape(sh.cs,sh.cx+(c.x-sh.cx)*Math.abs(s),sh.cy+(c.y-sh.cy)*Math.abs(s)+Math.sin(S.t*0.5)*0.1*v.r*(1-Math.abs(s))),k=Math.min(1,dt*2.2);m.w={x:m.w.x+(p.x-m.w.x)*k,y:m.w.y+(p.y-m.w.y)*k}}};

// ---- the visitor: a click or a key takes the controls, and without input the simulated player goes on ----
let lastIn=0,held=0;
function take(){lastIn=performance.now();if(USER)return;USER=true;document.body.classList.add('user');try{focus()}catch(e){}if(ST==='end')close()}
function give(){USER=false;document.body.classList.remove('user');bot.t=0;bot.wait=1.5;bot.offT=0;bot.mode='hold';bot.until=0}
if(!WATCH){const onPad=e=>e.target===PAD,stop=e=>e.stopImmediatePropagation();
  addEventListener('pointerdown',e=>{if(!USER){if(e.pointerType==='touch'){if(onPad(e))stop(e);return}take()}held++;lastIn=performance.now()},true);
  addEventListener('click',()=>take(),true); // (a finger: a tap takes over, and the next touch on the pad steers)
  addEventListener('pointermove',e=>{if(!USER)return;if(held||e.target!==document.documentElement&&e.target!==document.body&&e.target!==STAGE)lastIn=performance.now()},true);
  ['pointerup','pointercancel'].forEach(k=>addEventListener(k,()=>{held=0},true));
  addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;const k=e.key.toLowerCase();if(k!=='f'&&k!=='o'&&k!=='e')return;take();if(e.repeat||ST!=='mine')return;const m=cur.meter,h=cur.hot.find(h=>!h.stab);
    if(k==='f'){if(m.over==='offer')overdrillChoice(false)}else if(k==='o'){if(m.over==='offer')overdrillChoice(true)}else if(h)pin(cur,h)})} // (F and O as in the game; E there aims a Stabilizer on the map, here it sets the missing one)

// ---- every frame ----
function paint(){fit();if(ST!=='held'&&ST!=='end')updateMeterUI()}
function run(sim){for(let left=sim;left>1e-6;left-=1/60)step(Math.min(left,1/60))}
let last=0;function loop(now){requestAnimationFrame(loop);const real=Math.min(0.1,Math.max(0,(now-last)/1000));last=now;if(USER&&!held&&now-lastIn>BACK)give();
  if(ST==='held'){tS+=real;if(tS>=HOLD){if(ONCE)ST='end';else close()}}
  else run(real*(USER&&ST==='mine'?1:RATE));paint()}
requestAnimationFrame(t=>{last=t;loop(t)});
"""

page = '\n'.join([
  '<!DOCTYPE html>', '<!-- Built by tools/build_meter.py out of datascraper.html at commit %s. Do not edit this file: change the script, then build again. -->' % SHA,
  '<html lang="en"><head><meta charset="utf-8"><title>The old drill console</title><meta name="viewport" content="width=device-width,initial-scale=1,minimum-scale=1">',
  '<style>', root, css, tiles, slim, CSS, '</style>',
  "<script>if(new URLSearchParams(location.search).get('bg')==='dark')document.documentElement.className='dark'</script></head><body class=\"hudB\">",
  '<div id="stage">', HTML, '</div>', '<script>', '(()=>{', "'use strict';",
  STUBS, '// ==== cut from datascraper.html at commit %s ====' % SHA, '\n'.join(GAME), DRIVER, '})()', '</script></body></html>', ''])
out = os.path.join(ROOT, 'meter.html')
io.open(out, 'w', encoding='utf-8', newline='\n').write(page)
print('meter.html: %d KB' % (len(page.encode('utf-8')) // 1024))
