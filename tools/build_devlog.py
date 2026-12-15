"""Build the dev log pages from devlog/posts/<week>.md and devlog/builds.json.

Usage (from the repo root): python tools/build_devlog.py

Writes devlog/index.html (every week, newest first) and devlog/<week>/index.html (one post each,
with that week's full list of changes from git and a link to its playable build, which the Pages
workflow unpacks to devlog/<week>/play/ with tools/devlog_snapshots.py).

A post file looks like:
    TITLE: Short title
    SUMMARY:
    - bullet
    - bullet
    BODY:
    Paragraph one.

    Paragraph two.

    IMG: picture.jpg | A caption (the image goes in devlog/img/<week>/)

To add a week: append it to builds.json (sha null while the week is still going, the week's last
master commit once it's over), write devlog/posts/<week>.md, run this, commit.
"""
import datetime, html, json, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DL = os.path.join(ROOT, 'devlog')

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
<nav><a href="{root}devlog/">All weeks</a><a href="{root}">Play the latest</a></nav></header>
{body}
<footer>Astroscraper is a squad tactics and mining game, built a week at a time.
Each post links to the game exactly as it stood when that week ended; old builds keep their own saves.</footer>
</div></body></html>
"""


def parse_post(path):
    title, summary, body, mode = '', [], [], None
    for line in open(path, encoding='utf-8').read().splitlines():
        if line.startswith('TITLE:'):
            title = line[6:].strip()
        elif line.strip() == 'SUMMARY:':
            mode = 's'
        elif line.strip() == 'BODY:':
            mode = 'b'
        elif mode == 's' and line.strip().startswith('- '):
            summary.append(line.strip()[2:])
        elif mode == 'b':
            body.append(line)
    paras = [p.strip().replace('\n', ' ') for p in '\n'.join(body).split('\n\n') if p.strip()]
    return title, summary, paras


def safe(text):
    """Escape, but keep the <strong> tags posts may use."""
    return html.escape(text, quote=False).replace('&lt;strong&gt;', '<strong>').replace('&lt;/strong&gt;', '</strong>')


def block(text, week):
    """A body paragraph, or a figure for a line 'IMG: file.jpg | caption' (images live in devlog/img/<week>/)."""
    if text.startswith('IMG:'):
        f, _, cap = text[4:].partition('|')
        src = f'../img/{week}/{f.strip()}'
        cap = cap.strip()
        return (f'<figure><a href="{src}"><img src="{src}" alt="{html.escape(cap)}" loading="lazy"></a>'
                f'<figcaption>{safe(cap)}</figcaption></figure>')
    return f'<p>{safe(text)}</p>'


def fmt(d):
    return datetime.date.fromisoformat(d).strftime('%b %-d') if os.name != 'nt' else \
        datetime.date.fromisoformat(d).strftime('%b %#d')


def changes(start, end):
    out = subprocess.check_output(
        ['git', '-C', ROOT, 'log', '--reverse', '--no-merges', '--format=%ad\t%s', '--date=short',
         f'--since={start}T00:00:00', f'--until={end}T23:59:59', 'origin/master'], text=True, encoding='utf-8')
    rows = [l.split('\t', 1) for l in out.splitlines() if '\t' in l]
    return [(d, s) for d, s in rows if start <= d <= end]


def main():
    builds = json.load(open(os.path.join(DL, 'builds.json'), encoding='utf-8'))
    today = datetime.date.today().isoformat()
    posts = []
    for i, b in enumerate(builds):
        p = os.path.join(DL, 'posts', b['week'] + '.md')
        if not os.path.exists(p):
            continue
        title, summary, paras = parse_post(p)
        posts.append(dict(b, n=i + 1, title=title, summary=summary, paras=paras,
                          open=b.get('sha') is None, changes=changes(b['start'], b['end'])))
    for j, p in enumerate(posts):
        span = f"{fmt(p['start'])} – {fmt(min(p['end'], today) if p['open'] else p['end'])}"
        prev_ = posts[j - 1] if j > 0 else None
        next_ = posts[j + 1] if j + 1 < len(posts) else None
        playnote = 'the live game, this week is still going' if p['open'] else f"build {p['sha'][:7]}, as of {fmt(p['end'])}"
        chg = ''.join(f'<li><span class="d">{fmt(d)}</span>{html.escape(s)}</li>' for d, s in p['changes'])
        body = f"""<p class="meta"><span class="wk">Week {p['n']}</span> · {span}{' · in progress' if p['open'] else ''}</p>
<h1>{html.escape(p['title'])}</h1>
<a class="play" href="play/"><span class="tri">▶</span> Play this version <small>{playnote}</small></a>
<div class="panel summary"><ul>{''.join(f'<li>{safe(s)}</li>' for s in p['summary'])}</ul></div>
<div class="body">{''.join(block(t, p['week']) for t in p['paras'])}</div>
<details><summary>Every change this week ({len(p['changes'])})</summary><ul class="changes">{chg}</ul></details>
<div class="pager"><span>{f'<a href="../{prev_["week"]}/">← Week {prev_["n"]}: {html.escape(prev_["title"])}</a>' if prev_ else ''}</span>
<span>{f'<a href="../{next_["week"]}/">Week {next_["n"]}: {html.escape(next_["title"])} →</a>' if next_ else ''}</span></div>"""
        os.makedirs(os.path.join(DL, p['week']), exist_ok=True)
        with open(os.path.join(DL, p['week'], 'index.html'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(page(f"Week {p['n']}: {p['title']} · Astroscraper dev log", body, '../../'))
        p['span'] = span
    cards = ''.join(f"""<a class="panel card" href="{p['week']}/"><span class="meta"><span class="wk">Week {p['n']}</span> · {p['span']}{' · in progress' if p['open'] else ''}</span>
<h2>{html.escape(p['title'])}</h2><ul>{''.join(f'<li>{safe(s)}</li>' for s in p['summary'])}</ul>
<div class="foot"><b>Read more →</b> · {len(p['changes'])} changes · playable build</div></a>""" for p in reversed(posts))
    body = f"""<h1>Dev log</h1>
<p class="lede">How Astroscraper came together, one week at a time: from a small tower-defence prototype
to a squad tactics and mining game around a walking mining Rig. Every post links to the game exactly as it was that week, so you can play the whole history.</p>
{cards}"""
    with open(os.path.join(DL, 'index.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(page('Astroscraper dev log', body, '../'))
    print('built', len(posts), 'posts')


if __name__ == '__main__':
    main()
