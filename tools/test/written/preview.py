"""Usage: python3 tools/test/written/preview.py <out.html> <slug> [harness.js]

Assemble a local preview of a written concept map page, teaching/labs/maps/<slug>.html, from the
real layout, head include and page file, the way Jekyll would. There is no Jekyll on this machine.
Assets that exist in the repository as plain files (the engine, map.css, shell.css, the worksheet
PDFs) are taken from the working tree, so a change shows before it is pushed; anything Jekyll
generates (the site stylesheet) comes from the live site. With harness.js, its script goes in before
</body>, and the page can be driven through its hash (see run.sh).
"""
import datetime
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SITE = "https://subhadipchowdhury.github.io"
out_path, slug = sys.argv[1], sys.argv[2]
harness = Path(sys.argv[3]).read_text(encoding="utf-8") if len(sys.argv) > 3 else ""


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith("#"):
            k, v = line.split(":", 1)
            v = v.strip()
            if v.startswith('"'):
                v = json.loads(v)          # the builds write strings JSON-quoted
            fm[k.strip()] = {"false": False, "true": True}.get(v, v) if isinstance(v, str) else v
    return fm, text[m.end():]


def asset(path):
    """A site path as a URL: the working-tree file if it is a plain file there, else the live site."""
    local = REPO / path.lstrip("/")
    if local.is_file() and not local.read_bytes().startswith(b"---"):
        return local.as_uri()
    if path.endswith("/") and (REPO / path.strip("/")).with_suffix(".html").is_file():
        return (REPO / path.strip("/")).with_suffix(".html").as_uri()
    return SITE + path


page, body = front((REPO / f"teaching/labs/maps/{slug}.html").read_text(encoding="utf-8"))
content = body.replace("{% raw %}", "").replace("{% endraw %}", "")
_, layout = front((REPO / "_layouts/map-written.html").read_text(encoding="utf-8"))
head = (REPO / "_includes/head.html").read_text(encoding="utf-8")
toggle = (REPO / "_includes/theme_toggle.html").read_text(encoding="utf-8")


def liquid(s):
    s = re.sub(r"{% comment %}.*?{% endcomment %}", "", s, flags=re.S)
    s = re.sub(r"{% if include.math %}(.*?){% endif %}", r"\1", s, flags=re.S)   # the map layout includes head.html with math=true
    s = re.sub(r"{% if page.robots == false %}(.*?){% endif %}", r"\1" if page.get("robots") is False else "", s, flags=re.S)
    s = re.sub(r"{% if page.title != ['\"]Home['\"] %}(.*?){% endif %}", r"\1", s, flags=re.S)
    s = re.sub(r"{% if page\.(\w+) %}(.*?){% endif %}", lambda m: m.group(2) if page.get(m.group(1)) else "", s, flags=re.S)
    s = re.sub(r"{% assign [^%]*%}", "", s)
    s = re.sub(r"{{ '([^']+)' \| relative_url }}", lambda m: asset(m.group(1)), s)
    s = re.sub(r"{{ page\.(\w+) \| relative_url }}", lambda m: asset(page[m.group(1)]), s)
    s = re.sub(r"{{ '([^']+)' \| append: [^}]*}}", "", s)
    s = s.replace("{{ meta_description | escape }}", page.get("description", ""))
    s = s.replace("{{ canonical_url }}", f"{SITE}/teaching/labs/maps/{slug}/").replace("{{ og_image }}", "")
    s = s.replace('{{ site.time | date: "%Y" }}', str(datetime.date.today().year))
    s = s.replace("{{ src | relative_url }}", "").replace("{{ include.variant }}", "bar")
    s = re.sub(r"{{ page\.(\w+) }}", lambda m: str(page.get(m.group(1), "")), s)
    return s


out = liquid(layout).replace("{% include head.html math=true %}", liquid(head))
out = out.replace('{% include theme_toggle.html variant="bar" %}', liquid(toggle))
out = out.replace("{{ content }}", content)
out = out.replace("<head>", "<head><script>try{if(/(^|[#&])light/.test(location.hash))localStorage.setItem('theme','light');"
                  "if(/(^|[#&])dark/.test(location.hash))localStorage.setItem('theme','dark');}catch(e){}</script>", 1)
left = re.findall(r"{[{%][^}]*[}%]}", out.split('<script type="application/json" id="cm-data">')[0])
assert not left, left[:5]
if harness:
    out = out.replace("</body>", harness + "</body>")
Path(out_path).write_text(out, encoding="utf-8")
print("preview written", len(out))
