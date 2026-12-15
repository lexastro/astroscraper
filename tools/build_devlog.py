"""Build the dev log pages from devlog/posts.json and devlog/posts/<slug>.md.

Usage (from the repo root): python tools/build_devlog.py

Writes devlog/index.html (every post, grouped by era), devlog/<slug>/index.html (one post each),
devlog/changes/index.html (every change, week by week, from git), and small redirects from the old
weekly addresses (devlog/2026-wNN/). Each post links to its playable build, which the Pages workflow
unpacks to devlog/play/<sha7>/ with tools/devlog_snapshots.py; a post whose sha is null links to
the live game.

A post file looks like:
    TITLE: Short title
    THUMB: picture.jpg   (optional: the index card's picture; else the post's first still image)
    SUMMARY:
    - bullet
    BODY:
    ## A subheading

    Paragraph one.

    IMG: picture.jpg | A caption (the image goes in devlog/img/<slug>/; .gif works too)

To add a post: add it to posts.json (sha null while it is still the live game, a master commit
once it's settled), write devlog/posts/<slug>.md, run this, commit.
"""
import datetime, html, json, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DL = os.path.join(ROOT, 'devlog')
FIRST_DAY = '2026-10-26'

CSS = """
:root{--bg:#0b0e12;--panel:#141a21;--panel2:#1c242e;--fg:#d7dde5;--muted:#7f8b98;--line:#2a3440;
--accent:#f2b63c;--dat:#9ad36a;--ally:#5ec8ff;--mono:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;
--sans:"IBM Plex Sans",system-ui,-apple-system,Segoe UI,sans-serif;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.65 var(--sans)}
a{color:var(--accent)}
.wrap{max-width:760px;margin:0 auto;padding:32px 20px 64px}
header.top{display:flex;align-items:baseline;justify-content:space-between;gap:12px;flex-wrap:wrap;
border-bottom:1px solid var(--line);padding-bottom:14px;margin-bottom:28px}
.brand{font:500 13px var(--mono);letter-spacing:.18em;text-transform:uppercase;color:var(--accent);text-decoration:none}
.brand b{color:var(--fg);font-weight:500}
nav a{font:12px var(--mono);color:var(--muted);text-decoration:none;margin-left:16px}
nav a:hover{color:var(--accent)}
h1{font:500 26px/1.25 var(--mono);margin:0 0 6px;color:var(--fg)}
.lede{color:var(--muted);margin:0 0 28px}
.meta{font:12px var(--mono);color:var(--muted);letter-spacing:.06em;text-transform:uppercase}
.meta .wk{color:var(--accent)}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:18px 22px;margin:0 0 18px}
.summary{border-left:3px solid var(--accent)}
.summary ul{margin:0;padding-left:18px}
.summary li{margin:3px 0}
.summary li::marker{color:var(--accent)}
.body p{margin:0 0 1.05em}
.body h2{font:500 17px/1.35 var(--mono);color:var(--accent);margin:34px 0 12px;padding-top:14px;border-top:1px solid var(--line)}
.body h2:first-child{margin-top:8px}
figure{margin:22px 0 26px;text-align:center}
figure a{display:inline-block;max-width:100%}
figure img{display:block;max-width:100%;max-height:560px;width:auto;height:auto;border:1px solid var(--line);border-radius:6px;background:var(--panel)}
figcaption{font:12.5px/1.5 var(--mono);color:var(--muted);margin-top:8px;text-align:left}
.play{display:inline-flex;align-items:center;gap:10px;background:var(--panel2);border:1px solid var(--accent);
color:var(--fg);font:500 13px var(--mono);text-decoration:none;padding:10px 16px;border-radius:20px;margin:6px 0 22px}
.play:hover{background:#26303c}
.play .tri{color:var(--accent)}
.play small{color:var(--muted);font-weight:400}
details{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:12px 18px;margin:22px 0}
summary{cursor:pointer;font:500 13px var(--mono);color:var(--accent)}
.changes{list-style:none;padding:0;margin:12px 0 0;font-size:13.5px}
.changes li{padding:6px 0;border-top:1px solid var(--line)}
.changes .d{font:11px var(--mono);color:var(--muted);margin-right:8px}
.pager{display:flex;justify-content:space-between;gap:12px;margin-top:30px;font:13px var(--mono)}
.pager a{text-decoration:none}
.card{display:block;text-decoration:none;color:var(--fg);transition:border-color .15s}
.card:hover{border-color:var(--accent)}
.card h2{font:500 18px/1.3 var(--mono);margin:4px 0 10px;color:var(--fg)}
.card ul{margin:0;padding-left:18px;color:var(--muted);font-size:14px}
.card ul li::marker{color:var(--accent)}
.card .foot{margin-top:10px;font:12px var(--mono);color:var(--muted)}
.card .foot b{color:var(--accent);font-weight:500}
.card{display:flex;gap:18px;align-items:flex-start}
.card .txt{flex:1;min-width:0}
.card .thumb{flex:0 0 150px;width:150px;height:110px;object-fit:cover;border-radius:4px;border:1px solid var(--line);margin-top:4px}
@media(max-width:560px){.card{flex-direction:column-reverse}.card .thumb{width:100%;height:150px;flex-basis:auto}}
.era{margin:38px 0 14px}
.era h2{font:500 13px var(--mono);letter-spacing:.16em;text-transform:uppercase;color:var(--accent);margin:0}
.era p{margin:4px 0 0;color:var(--muted);font-size:14px}
.weekhead{font:500 15px var(--mono);margin:26px 0 4px}
footer{margin-top:40px;border-top:1px solid var(--line);padding-top:14px;font:12px var(--mono);color:var(--muted)}
"""

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500'
         '&family=IBM+Plex+Sans:wght@400;600&display=swap">')


def page(title, body, root):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
{FONTS}
<style>{CSS}</style>
</head><body><div class="wrap">
<header class="top"><a class="brand" href="{root}devlog/"><b>Astroscraper</b> · dev log</a>
<nav><a href="{root}devlog/">All posts</a><a href="{root}devlog/changes/">Every change</a><a href="{root}">Play the latest</a></nav></header>
{body}
<footer>Astroscraper is a squad tactics and mining game, built in the open.
Each post links to the game exactly as it stood at that point; old builds keep their own saves.</footer>
</div></body></html>
"""


def parse_post(path):
    title, summary, body, mode, thumb = '', [], [], None, None
    for line in open(path, encoding='utf-8').read().splitlines():
        if line.startswith('TITLE:'):
            title = line[6:].strip()
        elif line.startswith('THUMB:'):
            thumb = line[6:].strip()
        elif line.strip() == 'SUMMARY:':
            mode = 's'
        elif line.strip() == 'BODY:':
            mode = 'b'
        elif mode == 's' and line.strip().startswith('- '):
            summary.append(line.strip()[2:])
        elif mode == 'b':
            body.append(line)
    paras = [p.strip().replace('\n', ' ') for p in '\n'.join(body).split('\n\n') if p.strip()]
    return title, summary, paras, thumb


def safe(text):
    """Escape, but keep the <strong> tags posts may use."""
    return html.escape(text, quote=False).replace('&lt;strong&gt;', '<strong>').replace('&lt;/strong&gt;', '</strong>')


def block(text, slug):
    """A paragraph, a '## subheading', or a figure for 'IMG: file.jpg | caption' (from devlog/img/<slug>/)."""
    if text.startswith('IMG:'):
        f, _, cap = text[4:].partition('|')
        src = f'../img/{slug}/{f.strip()}'
        cap = cap.strip()
        return (f'<figure><a href="{src}"><img src="{src}" alt="{html.escape(cap)}" loading="lazy"></a>'
                f'<figcaption>{safe(cap)}</figcaption></figure>')
    if text.startswith('## '):
        return f'<h2>{safe(text[3:])}</h2>'
    return f'<p>{safe(text)}</p>'


def fmt(d):
    return datetime.date.fromisoformat(d).strftime('%b %#d' if os.name == 'nt' else '%b %-d')


def span(a, b):
    return fmt(a) if a == b else f'{fmt(a)} – {fmt(b)}'


def changes(start, end):
    out = subprocess.check_output(
        ['git', '-C', ROOT, 'log', '--reverse', '--no-merges', '--format=%ad\t%s', '--date=short',
         f'--since={start}T00:00:00', f'--until={end}T23:59:59', 'origin/master'], text=True, encoding='utf-8')
    rows = [l.split('\t', 1) for l in out.splitlines() if '\t' in l]
    return [(d, s) for d, s in rows if start <= d <= end]


def write(rel, text):
    path = os.path.join(DL, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)


def main():
    cfg = json.load(open(os.path.join(DL, 'posts.json'), encoding='utf-8'))
    today = datetime.date.today().isoformat()
    posts = []
    for era in cfg['eras']:
        for p in era['posts']:
            title, summary, paras, thumb = parse_post(os.path.join(DL, 'posts', p['slug'] + '.md'))
            imgs = [t[4:].partition('|')[0].strip() for t in paras if t.startswith('IMG:')]
            live = p.get('sha') is None
            posts.append(dict(p, era=era['title'], title=title, summary=summary, paras=paras, live=live,
                              thumb=thumb or next((i for i in imgs if not i.endswith('.gif')), None),
                              when=span(p['start'], min(p['end'], today) if live else p['end'])))
    for j, p in enumerate(posts):
        prev_ = posts[j - 1] if j > 0 else None
        next_ = posts[j + 1] if j + 1 < len(posts) else None
        if p['live']:
            play = '<a class="play" href="../../"><span class="tri">▶</span> Play the live game <small>this is where it stands today</small></a>'
        else:
            play = (f'<a class="play" href="../play/{p["sha"][:7]}/"><span class="tri">▶</span> Play this version '
                    f'<small>build {p["sha"][:7]}, as of {fmt(p["end"])}</small></a>')
        body = f"""<p class="meta"><span class="wk">{html.escape(p['era'])}</span> · {p['when']}</p>
<h1>{html.escape(p['title'])}</h1>
{play}
<div class="panel summary"><ul>{''.join(f'<li>{safe(s)}</li>' for s in p['summary'])}</ul></div>
<div class="body">{''.join(block(t, p['slug']) for t in p['paras'])}</div>
<p class="meta"><a href="../changes/">Every change, week by week →</a></p>
<div class="pager"><span>{f'<a href="../{prev_["slug"]}/">← {html.escape(prev_["title"])}</a>' if prev_ else ''}</span>
<span>{f'<a href="../{next_["slug"]}/">{html.escape(next_["title"])} →</a>' if next_ else ''}</span></div>"""
        write(f"{p['slug']}/index.html", page(f"{p['title']} · Astroscraper dev log", body, '../../'))

    # index: posts grouped by era, oldest era first so the story reads top to bottom
    out = []
    for era in cfg['eras']:
        mine = [p for p in posts if p['era'] == era['title']]
        out.append(f'<div class="era"><h2>{html.escape(era["title"])}</h2><p>{html.escape(era["blurb"])}</p></div>')
        for p in mine:
            thumb = f'<img class="thumb" src="img/{p["slug"]}/{p["thumb"]}" alt="" loading="lazy">' if p['thumb'] else ''
            out.append(f"""<a class="panel card" href="{p['slug']}/"><div class="txt"><span class="meta">{p['when']}{' · live' if p['live'] else ''}</span>
<h2>{html.escape(p['title'])}</h2><ul>{''.join(f'<li>{safe(s)}</li>' for s in p['summary'])}</ul>
<div class="foot"><b>Read more →</b> · playable build</div></div>{thumb}</a>""")
    body = f"""<h1>Dev log</h1>
<p class="lede">How Astroscraper came together: from a small tower-defence prototype to a squad tactics and mining
game around a walking mining Rig. Each post covers one milestone and links to the game exactly as it was then, so you
can play the whole history. For the full list of changes, see <a href="changes/">every change, week by week</a>.</p>
{''.join(out)}"""
    write('index.html', page('Astroscraper dev log', body, '../'))

    # every change, one ISO week at a time
    d = datetime.date.fromisoformat(FIRST_DAY)
    weeks = []
    while d.isoformat() <= today:
        e = d + datetime.timedelta(days=6)
        rows = changes(d.isoformat(), e.isoformat())
        if rows:
            weeks.append((d, e, rows))
        d = e + datetime.timedelta(days=1)
    secs = []
    for n, (a, e, rows) in enumerate(weeks, 1):
        lis = ''.join(f'<li><span class="d">{fmt(x)}</span>{html.escape(s)}</li>' for x, s in rows)
        secs.append(f'<details{" open" if n == len(weeks) else ""}><summary>Week {n} · {span(a.isoformat(), min(e.isoformat(), today))} · '
                    f'{len(rows)} changes</summary><ul class="changes">{lis}</ul></details>')
    body = f"""<h1>Every change</h1>
<p class="lede">Every update to the game, oldest first, exactly as it appeared in the game's What's new list.</p>
{''.join(reversed(secs))}"""
    write('changes/index.html', page('Every change · Astroscraper dev log', body, '../../'))

    for old, new in cfg['redirects'].items():
        write(f'{old}/index.html', f'<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=../{new}/">'
              f'<link rel="canonical" href="../{new}/"><a href="../{new}/">This post has moved.</a>\n')
    print('built', len(posts), 'posts,', len(weeks), 'weeks of changes')


if __name__ == '__main__':
    main()
