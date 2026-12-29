"""Build lessons.html: the first six cards of the game's Training menu, on their own, for embedding in another page.

Usage (from the repo root):  python tools/build_lessons.py

The cards' pictures, texts and styles are cut out of datascraper.html, so the page shows what the game shows and can be
rebuilt whenever the lessons change. Each card is a link that opens the game in a new tab on that lesson (?lesson=<id>).
Every cut must match exactly once: if the game's code has moved, the script stops and says which piece it could not find.
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'datascraper.html')
OUT = os.path.join(ROOT, 'lessons.html')

# The lessons on the Training menu, in the menu's order, and how many of them to show.
# (The game builds this order by inserting 'drain' and 'gear' in front of 'build', and hiding the old 'mine' lesson:
# the checks in order_checks() fail if that changes, so this list is looked at again.)
ORDER = ['drain', 'gear', 'build', 'troops', 'defend', 'dense', 'sector']
SHOW = 6

STR = r"""('(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*")"""  # a JavaScript string, kept exactly as written


def die(msg):
    sys.exit('build_lessons.py: ' + msg)


def once(s, needle, what):
    n = s.count(needle)
    if n != 1:
        die('%s: expected once, found %d times: %r' % (what, n, needle[:70]))
    return s.index(needle)


def order_checks(s):
    for needle, what in [("TUT_LEVELS.splice(1,0,\r\n {id:'drain',", "the 'drain' lesson is inserted second"),
                         ("TUT_LEVELS.splice(2,0,\r\n {id:'gear',", "the 'gear' lesson is inserted third"),
                         ("{id:'mine',name:'First Light',topic:'Mining Resources',plain:true,hidden:true,", "the old 'mine' lesson is hidden"),
                         ("const TUT_SHOWN=()=>TUT_LEVELS.filter(l=>!l.hidden);", 'the menu shows every lesson that is not hidden')]:
        once(s, needle, what)
    ids = re.findall(r"\r\n \{id:'([a-z]+)',name:", s[once(s, 'const TUT_LEVELS=[', 'lesson list'):once(s, 'const TUT_SHOWN=', 'lesson list end')])
    if ids != ['mine', 'build', 'troops', 'defend', 'dense', 'sector']:
        die('the lesson list changed: %r' % ids)


def lesson(s, lid):
    """One lesson's card texts, as JavaScript source."""
    at = once(s, "{id:'%s',name:" % lid, 'lesson ' + lid)
    def after(key):
        m = re.compile(key + STR).search(s, at)
        if not m or m.start() - at > 6000:
            die('lesson %s: %s not found near its start' % (lid, key))
        return m
    topic, blurb = after('topic:').group(1), after('blurb:').group(1)
    m = re.compile(r"medals:\[\{id:'[a-z]+',name:" + STR + ',desc:' + STR + r"[\s\S]{0,700}?\r\n\s+\{id:'[a-z]+',name:" + STR + ',desc:' + STR).search(s, at)
    if not m or m.start() - at > 6000:
        die('lesson %s: its two medals were not found' % lid)
    return "{id:'%s',topic:%s,blurb:%s,medals:[[%s,%s],[%s,%s]]}" % (lid, topic, blurb, m.group(1), m.group(2), m.group(3), m.group(4))


def main():
    s = io.open(SRC, encoding='utf-8', newline='').read()
    order_checks(s)
    # the pictures: the game's own code for them (some shapes are worked out by a little JavaScript)
    a, b = once(s, 'const TUT_ART={', 'lesson pictures'), once(s, 'const tutMedalHtml=', 'end of the lesson pictures')
    art = s[a:b].replace('\r\n', '\n')
    pay = re.search(r'TUT_REWARD=(\d+),TUT_MEDAL_PAY=(\d+)', s) or re.search(r'TUT_REWARD=(\d+)[\s\S]{0,40}?TUT_MEDAL_PAY=(\d+)', s)
    if not pay:
        die('the lesson rewards were not found')
    # the styles: the game's colours and its rules for the cards
    r0 = once(s, ':root{\r\n  --bg:', 'colour variables')
    root = s[r0:s.index('}', r0) + 1].replace('\r\n', '\n')
    rules = [l for l in s.split('\r\n') if re.match(r'(\.overlay button\.tutLvl|\.tutLvl |\.tutStars|\.tutTip|\.tutMR|\.crystalIcon\{|\.crystalIcon\.condensed\{)', l)]
    if len(rules) < 16:
        die('only %d card style rules found' % len(rules))
    css = '\n'.join(rules).replace('.overlay button.tutLvl', 'a.tutLvl')
    font = re.search(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]+">', s)
    if not font:
        die("the game's font link was not found")
    cards = ',\n '.join(lesson(s, i) for i in ORDER[:SHOW])
    page = PAGE.replace('/*ROOT*/', root).replace('/*CARDCSS*/', css).replace('<!--FONT-->', font.group(0)) \
        .replace('/*ART*/', art).replace('/*CARDS*/', cards).replace('/*PAY*/', '%s,%s' % (pay.group(1), pay.group(2)))
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write(page)
    print('lessons.html: %d KB, %d cards (%s)' % (len(page.encode('utf-8')) // 1024, SHOW, ', '.join(ORDER[:SHOW])))


PAGE = r"""<!doctype html>
<!-- Built by tools/build_lessons.py from datascraper.html: do not edit by hand, run the script again. -->
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Astroscraper: Training lessons</title>
<link rel="icon" href="data:,">
<!--FONT-->
<style>
/*ROOT*/
html,body{margin:0;height:100%;overflow:hidden;background:transparent;color:var(--fg);font-family:var(--sans);font-size:13px}
:root{color-scheme:normal}
:root.dark{color-scheme:dark}html.dark,html.dark body{background:var(--bg)}
/* the cards are laid out at a fixed natural width and the whole block is scaled to the frame (fit(), below) */
#wrap{position:absolute;left:0;top:0;transform-origin:0 0}
#cards{display:grid;gap:12px}
a.tutLvl{font:inherit;text-decoration:none;cursor:pointer;box-sizing:border-box;min-width:0}
/*CARDCSS*/
</style></head><body>
<div id="wrap"><div id="cards"></div></div>
<script>
'use strict';
/*ART*/
const LESSONS=[
 /*CARDS*/];
const [PAY_DONE,PAY_MEDAL]=[/*PAY*/];
const q=new URLSearchParams(location.search);
if(q.get('bg')==='dark')document.documentElement.classList.add('dark');
// Where a card's link goes: the game, on that lesson. ?game=<address> points the links at another copy of the game.
const GAME=q.get('game')||'./';
const cards=document.getElementById('cards'),wrap=document.getElementById('wrap');
// One card per lesson, as on the game's Training menu: picture, topic, what it teaches, and three stars (finishing the
// lesson and its two medals). The stars are empty here: progress is kept in the game, not on this page.
cards.innerHTML=LESSONS.map(L=>{
  const rows=[{name:'Complete tutorial',desc:'Finish every step of the lesson',pay:PAY_DONE},...L.medals.map(m=>({name:m[0],desc:m[1],pay:PAY_MEDAL}))];
  return `<a class="tutLvl" href="${GAME}?lesson=${L.id}" target="_blank" rel="noopener" title="Play this lesson (opens the game in a new tab)"><span class="art">${TUT_ART[L.id]||''}</span><span class="b"><span class="h">${L.topic}</span><span class="d">${L.blurb}</span>`+
    `<span class="tutStars">${rows.map(()=>'<span>☆</span>').join('')}<span class="tutTip">${rows.map(r=>`<span class="tutMR"><span class="st">☆</span><span class="tx"><span class="nm">${r.name}</span><span class="ds">${r.desc}</span></span><span class="py">+${r.pay} <span class="crystalIcon condensed">⬢</span></span></span>`).join('')}</span></span></span></a>`}).join('');
// The stars show what each one is for on hover; a tap on them opens that panel and does not follow the card's link.
const tipFit=st=>{const t=st.querySelector('.tutTip');t.style.left='-4px';const r=t.getBoundingClientRect(),k=r.width/t.offsetWidth||1,over=r.right-(innerWidth-4);if(over>0)t.style.left=(-4-over/k)+'px'};
cards.querySelectorAll('.tutStars').forEach(st=>{st.onmouseenter=()=>tipFit(st);
  st.onclick=e=>{e.preventDefault();e.stopPropagation();const was=st.classList.contains('open');cards.querySelectorAll('.tutStars.open').forEach(o=>o.classList.remove('open'));if(!was){st.classList.add('open');tipFit(st)}}});
addEventListener('click',e=>{if(!e.target.closest('.tutStars'))cards.querySelectorAll('.tutStars.open').forEach(o=>o.classList.remove('open'))});
// Layouts: six in a row, three by two, or two by three, each at the natural width the game's menu gives it.
// fit() measures all three and uses the one that comes out largest in this frame, scaled to touch the frame's edges.
const LAYOUTS=[[6,1150],[3,720],[2,470]];
function measure(cols,w){cards.style.gridTemplateColumns=`repeat(${cols},minmax(0,1fr))`;cards.style.width=w+'px';return cards.offsetHeight}
function fit(){
  wrap.style.transform='none';let best=null;
  for(const [cols,w] of LAYOUTS){const h=measure(cols,w),k=Math.min(innerWidth/w,innerHeight/h);if(!best||k>best.k)best={cols,w,h,k}}
  measure(best.cols,best.w);
  wrap.style.transform=`translate(${Math.max(0,(innerWidth-best.w*best.k)/2)}px,${Math.max(0,(innerHeight-best.h*best.k)/2)}px) scale(${best.k})`;
  document.documentElement.dataset.layout=best.cols+' across, '+best.w+' x '+best.h;
}
addEventListener('resize',fit);fit();
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit); // (the text's height changes once the font is in)
</script></body></html>
"""

if __name__ == '__main__':
    main()
