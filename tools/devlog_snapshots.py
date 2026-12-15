"""Unpack each dev log post's playable build into the Pages site.

Usage: python3 tools/devlog_snapshots.py <repo dir> <site dir>

For every post in devlog/posts.json with a sha, writes the game as it stood at that commit to
<site>/devlog/play/<sha7>/ (the game file plus the assets it loads: vox/, icons/, ...), straight
from git history, so the repo itself holds no copies. Posts whose sha is null link to the live game.

Each copy gets a small script injected at the top of <head> that
  - keeps its saves apart from the live game's (every localStorage key gets a per-build prefix,
    so an old build can neither read nor overwrite today's progress), and
  - points its title-screen changelog at its own commit instead of today's master.
"""
import io, json, os, re, shutil, subprocess, sys, tarfile

SKIP_TOP = {'.github', 'devlog', 'concepts', 'docs', 'tools'}  # not needed to play


def shim(week, sha):
    return ("<script>/* dev log snapshot: saves kept apart from the live game */(function(){"
            "var P='devlog_%s:',S=Storage.prototype,g=S.getItem,s=S.setItem,r=S.removeItem;"
            "S.getItem=function(k){return g.call(this,P+k)};"
            "S.setItem=function(k,v){return s.call(this,P+k,v)};"
            "S.removeItem=function(k){return r.call(this,P+k)};"
            "var f=window.fetch;if(f)window.fetch=function(u,o){"
            "if(typeof u==='string'&&u.indexOf('api.github.com/repos/lexastro/astroscraper/commits')>=0)"
            "u=u.replace(/sha=[^&]*/,'sha=%s');return f.call(this,u,o)};})();</script>" % (week, sha))


def main(repo, site):
    with open(os.path.join(repo, 'devlog', 'posts.json'), encoding='utf-8') as fh:
        cfg = json.load(fh)
    shas = []
    for era in cfg['eras']:
        for p in era['posts']:
            if p.get('sha') and p['sha'] not in shas:
                shas.append(p['sha'])
    for sha in shas:
        tag = sha[:7]
        out = os.path.join(site, 'devlog', 'play', tag)
        shutil.rmtree(out, ignore_errors=True)
        os.makedirs(out)
        tar = subprocess.check_output(['git', '-C', repo, 'archive', '--format=tar', sha])
        with tarfile.open(fileobj=io.BytesIO(tar)) as t:
            members = [m for m in t.getmembers()
                       if m.name.split('/')[0] not in SKIP_TOP and not m.name.split('/')[-1].startswith('_')]
            t.extractall(out, members=members, **({'filter': 'data'} if hasattr(tarfile, 'data_filter') else {}))
        for name in ('index.html', 'datascraper.html'):
            p = os.path.join(out, name)
            if not os.path.exists(p):
                continue
            html = open(p, encoding='utf-8').read()
            html, n = re.subn(r'<head>', '<head>' + shim(tag, sha), html, count=1, flags=re.I)
            if not n:
                html = shim(tag, sha) + html
            open(p, 'w', encoding='utf-8').write(html)
        print(tag, '->', out)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
