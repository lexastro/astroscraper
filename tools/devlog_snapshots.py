"""Unpack each dev log week's playable build into the Pages site.

Usage: python3 tools/devlog_snapshots.py <repo dir> <site dir>

For every week in devlog/builds.json, writes the game as it stood at that week's commit to
<site>/devlog/<week>/play/ (the game file plus the assets it loads: vox/, icons/, ...), straight
from git history, so the repo itself holds no copies. A week whose sha is null (the week still in
progress) uses the repo's current HEAD.

Each copy gets a small script injected at the top of <head> that
  - keeps its saves apart from the live game's (every localStorage key gets a per-week prefix,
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
    with open(os.path.join(repo, 'devlog', 'builds.json'), encoding='utf-8') as fh:
        builds = json.load(fh)
    for b in builds:
        week = b['week']
        sha = b.get('sha') or subprocess.check_output(['git', '-C', repo, 'rev-parse', 'HEAD'], text=True).strip()
        out = os.path.join(site, 'devlog', week, 'play')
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
            html, n = re.subn(r'<head>', '<head>' + shim(week, sha), html, count=1, flags=re.I)
            if not n:
                html = shim(week, sha) + html
            open(p, 'w', encoding='utf-8').write(html)
        print(week, sha[:7], '->', out)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
