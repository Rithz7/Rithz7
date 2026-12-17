"""Draw pixel-style "Most Used Languages" cards (light and dark) from GitHub's GraphQL API.

Runs in GitHub Actions with GITHUB_TOKEN. Text is converted to outlines with
fontTools, so the SVGs look the same everywhere GitHub shows them.
"""
import json, os, sys, urllib.request
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
FONTS = {"pix": TTFont(HERE / "fonts/pixelify-sans-latin-700-normal.woff2"),
         "vt": TTFont(HERE / "fonts/vt323-latin-400-normal.woff2")}

QUERY = """query($login:String!){ user(login:$login){
  contributionsCollection{ totalCommitContributions totalPullRequestContributions contributionCalendar{ totalContributions } }
  repositories(first:100, ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC){ totalCount
    nodes{ name languages(first:10, orderBy:{field:SIZE, direction:DESC}){ edges{ size node{ name color } } } } }
  repositoriesContributedTo(first:1, contributionTypes:[COMMIT,PULL_REQUEST]){ totalCount } } }"""

def fetch(login, token):
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    data = json.load(urllib.request.urlopen(req))
    if "errors" in data: sys.exit(json.dumps(data["errors"]))
    return data["data"]["user"]

def text(font, s, x, y, size, fill):
    f = FONTS[font]; cmap = f.getBestCmap(); gs = f.getGlyphSet()
    sc = size / f["head"].unitsPerEm; pen = SVGPathPen(gs); cx = x
    for ch in s:
        g = cmap.get(ord(ch)) or cmap[ord("?")]
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y))); cx += gs[g].width * sc
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>', cx

THEMES = {
    "dark": dict(bg="#1b1a2e", line="#3a3858", ink="#efe8dc", lamp="#f4b770", muted="#a9a3c0", crt="#8fd6c8", track="#2e2c4a"),
    "light": dict(bg="#f1eef6", line="#dcd5e6", ink="#24203a", lamp="#9a5410", muted="#645e7a", crt="#1f6e61", track="#e4def0"),
}
# Pixel palette for language bars, in order of size
BAR = {"dark": ["#f4b770", "#8fd6c8", "#f2a7c3", "#b8c0ff", "#e58f5a", "#a9a3c0"],
       "light": ["#9a5410", "#1f6e61", "#a63d6c", "#5a5fa8", "#c7714f", "#645e7a"]}

def card(u, t, name):
    """Most used languages across public, non-fork repos, by bytes of code."""
    W, H = 640, 236
    langs = {}
    for r in u["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:6]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" shape-rendering="crispEdges">',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="2"/>']
    o.append(text("pix", "Most Used Languages", 40, 62, 32, t["lamp"])[0])
    bx, bw, by = 40, W - 80, 88
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="16" fill="{t["track"]}"/>')
    x = bx
    for i, (lang, size) in enumerate(top):
        w = round(bw * size / total)
        o.append(f'<rect x="{x}" y="{by}" width="{w}" height="16" fill="{BAR[name][i]}"/>'); x += w
    for i, (lang, size) in enumerate(top):
        col, row = i // 3, i % 3
        lx, ly = bx + col * 290, 148 + row * 34
        o.append(f'<rect x="{lx}" y="{ly-15}" width="14" height="14" fill="{BAR[name][i]}"/>')
        o.append(text("vt", f"{lang} {100*size/total:.2f}%", lx + 24, ly, 26, t["ink"])[0])
    o.append("</svg>")
    return "\n".join(o)

if __name__ == "__main__":
    login, out = sys.argv[1], Path(sys.argv[2])
    u = json.load(open(os.environ["STATS_JSON"])) if os.environ.get("STATS_JSON") else fetch(login, os.environ["GITHUB_TOKEN"])
    for name, t in THEMES.items():
        (out / f"stats-{name}.svg").write_text(card(u, t, name))
    print("wrote stats cards")
