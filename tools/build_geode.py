#!/usr/bin/env python3
"""Builds geode.html: the geodes opening between two stops, by themselves on a see-through page, for use in an iframe.

The animation is not made again here. Its code, timing and styles are cut out of today's datascraper.html (the geode screen of
the stop recap: rcpDraw, rcpOne, rcpCracks; the drawn geode; the gear tiles, names and texts; the roll of what a vein holds), so
after the game changes just run this again:

    python tools/build_geode.py

Every cut is found by its text. If a text is not in the game exactly once, the build stops and says which one.
What is written here by hand: the stand-ins for the rest of the game (STUBS) and the loop that deals one batch after another
(DRIVER). Options on the address: ?bg=dark (the screen's dark colour behind it), ?once (one batch, then stay on the result),
?n=3 to ?n=6 (always that many geodes)."""
import io, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = io.open(os.path.join(ROOT, 'datascraper.html'), encoding='utf-8', newline='').read().replace('\r\n', '\n')
LINES = SRC.split('\n')

def die(why): sys.exit('build_geode.py: ' + why + '. geode.html was not written.')
def at(start):
    """the number of the only line that begins with this text"""
    hit = [i for i, l in enumerate(LINES) if l.startswith(start)]
    if len(hit) != 1: die('%d lines begin with %r, expected 1' % (len(hit), start))
    return hit[0]
def line(start): return LINES[at(start)]
def cut(start, end, most=60):
    """from the line that begins with `start` up to, not including, the next line that begins with `end`"""
    a = at(start); b = next((i for i in range(a + 1, min(a + most, len(LINES))) if LINES[i].startswith(end)), None)
    if b is None: die('the end %r not found below %r' % (end, start))
    return '\n'.join(LINES[a:b])
def one(pattern, what):
    hit = re.findall(pattern, SRC)
    if len(hit) != 1: die('%d of %s, expected 1' % (len(hit), what))
    return hit[0]
def val(name):
    """one constant out of a shared line: NAME=<number, text, list or object>"""
    return 'const %s=%s;' % (name, one(r'(?:^|[\s,;])' + name + r'\s*=\s*(\{[^{}]*\}|\[[^\[\]]*\]|\'[^\']*\'|[\d.]+)\s*[,;]', 'constant ' + name))

# ---- the gear lists: only what the screen shows of a piece (its name, grade, colour, who wears it, what it does) ----
STR = r"'(?:[^'\\]|\\.)*'"
TXT = r'(?:' + STR + r'|`[^`]*`)'
used = set()
def gear(start, first, least):
    a = at(start); out = []
    for l in LINES[a + 1:a + 700]:
        m = re.match(r"\s*(\w+):\{(.*)$", l)
        if m and 'shelved' not in l and 'nrlOnly' not in l:
            f = {k: re.search(r"(?:^|,)" + k + r":(" + STR + ")", m.group(2)) for k in (first, 'name', 'tier', 'col')}
            s = re.search(r",solo:(" + TXT + r"(?:\+(?:[A-Z_]+|" + TXT + r"))*)", m.group(2)) or re.search(r",get solo\(\)\{return relTxt\((" + STR + "),", m.group(2))
            if s and all(f[k] for k in ('name', 'tier', 'col')) and (first != 'slot' or f['slot']):
                used.update(re.findall(r'\b[A-Z][A-Z]*_[A-Z_]+\b', re.sub(STR, '', s.group(1)))) # (numbers the text is put together with)
                out.append('  %s:{%s,solo:%s}' % (m.group(1), ','.join('%s:%s' % (k, f[k].group(1)) for k in f if f[k]), s.group(1)))
        if re.match(r'\s*\}', l) or l.rstrip().endswith('}};'): break
    if len(out) < least: die('only %d pieces read from %r' % (len(out), start))
    return start + '\n' + ',\n'.join(out) + '};'
kits, rig = gear('const KITS={', 'kind', 30), gear('const RIG_GEAR={', 'slot', 18)

GAME = [
  # colours, grades, the drawn geode
  line('const css=n=>'), val('HIVE_COL'), cut('const C={ally:', '// Tier colors reuse'), line('const TIER_NAME='), line('const tierName='), line('const TIER_COLOR='),
  cut('const geoHex=', "// a geode's tile"),
  # gear: names, texts, pictures
  *[val(n) for n in sorted(used)], kits, rig, val('GEAR_QL'), val('SQ_COL'), line('const RIG_NO_POOL='), line('const kitIds='), line('function gearName('),
  line('const geoP='), line('const geoName='), cut('const TUR_IC={slot:', 'const HUB_IC='), cut('const SQ_BAN_SVG=', '// ---- Gear tiles'),
  cut('const GT_IDS=', '// an empty Rig slot'), line('const gtSvg='), cut('function gearTile(', "// a blueprint's tile"), line('const gearTc='),
  cut('const LDN_FXC=', 'const LDN_IC='),
  # what a vein holds
  val('BAND_RIG_P'), val('BAND_GEAR_P'), line('const TIER_LADDER='), line('function veinLadder('), line('const TIER_ORDER_ALL='), line('function bandLadder('), line('const REWARD_CARDS='),
  cut('function bandRoll(', '// FIELD DRAIN, the vein'), line('const drainQl='),
  # who can wear it
  line('const RIG_SLOTS_ALL='), line('const RIG_SLOTS_OLD='), line('const rigOf='), line('const rigStashOf='), line('const rigWorn='), line('const rigOwned='),
  line('const gearFits='), line('const gearSlotOf='), line('const sqWorn='), line('const sqSlots='), line('const SQ_NAMES='), cut('function rcpWho(', '// ---- sound'),
  # the geode screen
  line('const rcpCalm='), line('const RCP_CH='), cut('function rcpDraw(', '// on to the army'),
]
# from rcpBuild, which builds all the recap's screens: the part that puts the geodes on theirs, and its two helpers
build = cut('  const N=D.geo.length,gs=rcpEl', '  ', 2) + '\n' + LINES[at('  const N=D.geo.length,gs=rcpEl') + 1]
if build.count('RCP.G=D.geo.map(') != 1 or build.count('snd:0}});') != 1: die('the geodes in rcpBuild have changed')
build = build[:build.index('snd:0}});') + 9]
tcof, lit = one(r',(tcOf=o=>gearTc\([^;\n]*?\?1:0\)),lit=', 'tcOf in rcpBuild'), one(r',(lit=c=>`color:color-mix[^`]*`),fresh=', 'lit in rcpBuild')
cap = int(one(r'const GEODE_CAP=(\d+),', 'GEODE_CAP'))

k = at('  --bg:#0b0e12;')
root = ':root{\n' + '\n'.join(LINES[k:next(i for i in range(k, k + 30) if LINES[i].startswith('}'))]) + '\n}'
tiles = cut('.gT{--z:56px', "/* a blueprint's tile")
css = '\n'.join([line('#rcp{position:fixed'), line('#rcp[hidden]'), line('#rcp b,#rcp h1'), line('#rcp .scr{'), line('#rcp .gT{'),
  cut('#rcp .gst{', '#rcp.still'), line('@media (prefers-reduced-motion:reduce){#rcp ')])
pic = one(r'background-image:url\((icons/gear-tiles\.webp[^)]*)\)', 'gear-tiles.webp in the styles')
dark = re.search(r'background:(#[0-9a-f]{6});', line('#rcp{position:fixed'))
if not dark: die('the recap\'s background colour was not found')
fonts = [one(r'<link rel="stylesheet" href="(https://fonts\.googleapis\.com/[^"]+)">', "the game's font link"), one(r"l\.href='(https://fonts\.googleapis\.com/css2\?family=Hanken[^']+)'", "the recap's font link")]

STUBS = r'''
// ---- stand-ins for the rest of the game (written in tools/build_geode.py) ----
const STOP_SPLIT=0,S=null,tierCards=()=>[],cardOpen=()=>false,fabUnlocked=()=>true,rigInPool=id=>!RIG_NO_POOL.has(id),nrlTileArt=()=>'',GT_SLOT_IC={},
  rigSlots=()=>RIG_SLOTS_OLD,rigSlotShut=()=>false,rigGoes=(P,slot)=>P.slot===slot,rcpSnd=()=>{},
  rcpEl=s=>document.getElementById('rcp').querySelector(s),RCP={on:true},RUN={};
let K=1;const uiZ=()=>K; // (the game's menu size: here how much the page is scaled, so that the canvas is as sharp as the screen)
'''

CSS = r"""
html,body{margin:0;height:100%;overflow:hidden;background:transparent}
:root{color-scheme:normal} /* (a frame is see-through only while its colour scheme is that of the page around it) */
html.dark,html.dark body{background:@DARK@}
/* laid out at a fixed natural size, then scaled to the frame (fit(), below) */
#rcp{inset:auto;left:0;top:0;width:@W@px;height:@H@px;background:none;transform-origin:0 0;pointer-events:none;transition:opacity .4s}
#rcp.off{opacity:0}
"""

DRIVER = r"""
// ---- one batch after another (written in tools/build_geode.py) ----
const Q=new URLSearchParams(location.search),ONCE=Q.has('once'),FIX=Math.min(GEODE_CAP,Math.max(0,parseInt(Q.get('n'),10)||0)),HOLD=5,OFF=.7, // (seconds: the result stays, then the stage is empty)
  COUNTS=[4,6,3,5],any=L=>L[Math.floor(Math.random()*L.length)],mix=L=>L.map(x=>[Math.random(),x]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]),rcp=document.getElementById('rcp');
let nB=0,was=new Set(),leaving=0;
// what the geodes hold is rolled as the game rolls a vein's zones: two of each grade of the zone's ladder, no piece twice, its quality by how much of its zone was drained
// (left out: the few pieces with no picture of their own, and what the batch before held)
function deal(n,C){const skip=new Set(was),L=[];let z=[];for(let i=0;L.length<n&&i<400;i++){if(!z.length){const T=bandLadder({band:any(['rim','dense','core'])});z=mix(T.concat(T))}
    const b=bandRoll(z.pop(),skip,C);if(b.k!=='gear'&&b.k!=='rig')continue;skip.add(b.k+':'+b.id);if(gtIdx(b.id,b.k==='rig')<0)continue;L.push({k:b.k,id:b.id,ql:b.k==='gear'?drainQl({d:.33+Math.random()*.9}):0})}
  was=new Set(L.map(g=>g.k+':'+g.id));return L}
// the army that could wear it: a squad of each class, some of them wearing something already
function army(){const N=mix(SQ_NAMES),R=()=>Math.random();return ['troop','troop','brawler','marksman','grenadier','rocket','mech'].map((kind,i)=>({name:N[i],kind,rank:Math.floor(R()*3),gear:R()<.3?any(kitIds().filter(id=>KITS[id].kind===kind)):null,uni:R()<.3?'spool':null}))}
function put(geo){const D={geo:geo.map(g=>({g}))},@TCOF@,@LIT@;rcpEl('.gst').innerHTML='<canvas class="fx"></canvas>';
@BUILD@
  }
function next(){const C=RUN.carry={sqs:army(),mods:{}};put(deal(FIX||COUNTS[nB%COUNTS.length],C));nB++;
  leaving=0;RCP.clock=rcpCalm()?999:0;RCP.last=0;RCP.ended=false;rcp.classList.remove('off');cancelAnimationFrame(RCP.raf);RCP.raf=requestAnimationFrame(rcpDraw)}
function rcpGeoDone(){if(!RCP.ended){RCP.ended=true;RCP.endC=RCP.clock}if(ONCE)return;const t=RCP.clock-RCP.endC-HOLD;if(t<0)return;if(!leaving){leaving=1;rcp.classList.add('off')}else if(t>OFF&&leaving===1){leaving=2;setTimeout(next)}}
function fit(){const w=innerWidth,h=innerHeight;if(!w||!h)return;K=Math.min(w/@W@,h/@H@);rcp.style.transform=`translate(${(w-@W@*K)/2}px,${(h-@H@*K)/2}px) scale(${K})`}
addEventListener('resize',fit);fit();
// it starts once the picture and the letters are there (or after 3 seconds without them)
const pic=new Image();pic.src='@PIC@';
Promise.race([Promise.all([pic.decode().catch(()=>{}),...[500,600,700].map(w=>document.fonts.load(w+' 16px "Hanken Grotesk"').catch(()=>{}))]),new Promise(r=>setTimeout(r,3000))]).then(next);
"""

W, H = 1400, 600 # (the natural size: room for the glow of six geodes on every side, and for the longest texts below. The geodes stand 40% down, as in the game)
if '--cy:40%' not in line('#rcp .gst{'): die('the geodes no longer stand 40% down: look at W and H again')
def fill(t):
    for a, b in (('@TCOF@', tcof), ('@LIT@', lit), ('@BUILD@', build), ('@W@', str(W)), ('@H@', str(H)), ('@DARK@', dark.group(1)), ('@PIC@', pic)): t = t.replace(a, b)
    return t
page = '\n'.join([
  '<!DOCTYPE html>', '<!-- Built by tools/build_geode.py out of datascraper.html. Do not edit this file: change the script, then build again. -->',
  '<html lang="en"><head><meta charset="utf-8"><title>Astroscraper: opening geodes</title><meta name="viewport" content="width=device-width,initial-scale=1">', '<link rel="icon" href="data:,">',
  *['<link rel="stylesheet" href="%s">' % f for f in fonts], '<style>', root, tiles, css, fill(CSS), '</style>',
  "<script>if(new URLSearchParams(location.search).get('bg')==='dark')document.documentElement.className='dark'</script></head><body>",
  '<div id="rcp" class="geo off"><div class="scr gsc"><div class="gst"></div></div></div>', '<script>', '(()=>{', "'use strict';",
  STUBS, 'const GEODE_CAP=%d;' % cap, '// ==== cut from datascraper.html ====', '\n'.join(GAME), fill(DRIVER), '})()', '</script></body></html>', ''])
io.open(os.path.join(ROOT, 'geode.html'), 'w', encoding='utf-8', newline='\n').write(page)
print('geode.html: %d KB, %d pieces' % (len(page.encode('utf-8')) // 1024, kits.count('\n') + rig.count('\n')))
