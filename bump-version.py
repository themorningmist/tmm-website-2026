"""Make browsers and CDNs fetch fresh CSS/JS after you change them.

Run it from the website folder after editing assets/js/config.js,
assets/js/main.js or assets/css/style.css, then re-upload the .html files:

    python3 bump-version.py          (Windows: py bump-version.py)

It adds (or updates) ?v=<number> on every CSS/JS link in all .html files,
e.g.  assets/js/config.js?v=20261207132800  - a new number each run
forces visitors' browsers and any CDN to download the new file.
Uses only standard Python; nothing to install.
"""
import os, re, sys, time

root = os.path.dirname(os.path.abspath(__file__))
ver = sys.argv[1] if len(sys.argv) > 1 else time.strftime("%Y%m%d%H%M%S")
pat = re.compile(r'((?:src|href)="(?:\.\./)*assets/(?:js|css)/[A-Za-z0-9_.-]+\.(?:js|css))(?:\?v=[A-Za-z0-9]+)?"')
pages = changed = 0
for dirpath, dirs, files in os.walk(root):
    dirs[:] = [d for d in dirs if d not in ("images", "assets", ".venv", "venv", "node_modules")]
    for f in files:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dirpath, f)
        s = open(p, encoding="utf-8").read()
        new, n = pat.subn(lambda m: m.group(1) + "?v=" + ver + '"', s)
        if n and new != s:
            open(p, "w", encoding="utf-8", newline="").write(new)
            changed += 1
        pages += 1
print("Version %s applied to %d of %d pages. Upload the .html files again." % (ver, changed, pages))
