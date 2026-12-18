#!/usr/bin/env python3
"""
Embed Graphik woff2 as base64 @font-face into an HTML file, making it self-contained.

Usage:
    python3 embed-fonts.py path/to/site.html            # edits in place
    python3 embed-fonts.py path/to/site.html out.html   # writes a copy

It replaces the marker  /*__GRAPHIK_FONT_FACES__*/  inside the file's <style>
with @font-face rules whose src is a base64 data: URL. Run it as the LAST step,
after the content is final. Re-running is safe (it re-inserts at the same marker
only if present; otherwise it injects right after the first <style> tag).

Default weight set = the upright weights the template uses plus two italics.
Add/remove entries in FONTS below if you need more (e.g. all italics).
"""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = os.path.join(HERE, "assets", "fonts")

# (filename, font-weight, font-style)
FONTS = [
    ("Graphik-Light-Web.woff2",        300, "normal"),
    ("Graphik-Regular-Web.woff2",      400, "normal"),
    ("Graphik-RegularItalic-Web.woff2",400, "italic"),
    ("Graphik-Medium-Web.woff2",       500, "normal"),
    ("Graphik-Semibold-Web.woff2",     600, "normal"),
    ("Graphik-SemiboldItalic-Web.woff2",600,"italic"),
    ("Graphik-Bold-Web.woff2",         700, "normal"),
]

MARKER = "/*__GRAPHIK_FONT_FACES__*/"

def face(path, weight, style):
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return (
        '@font-face{font-family:"Graphik";'
        f'font-weight:{weight};font-style:{style};font-display:swap;'
        f'src:url(data:font/woff2;base64,{b64}) format("woff2");}}'
    )

def main():
    if len(sys.argv) < 2:
        sys.exit("usage: embed-fonts.py site.html [out.html]")
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src
    html = open(src, encoding="utf-8").read()

    rules = []
    for name, w, s in FONTS:
        p = os.path.join(FONTDIR, name)
        if not os.path.exists(p):
            sys.exit(f"missing font: {p}")
        rules.append(face(p, w, s))
    block = "\n".join(rules)

    if MARKER in html:
        html = html.replace(MARKER, block, 1)
    else:
        # idempotency / fallback: drop any prior embedded faces, then inject after first <style>
        html = re.sub(r'@font-face\{font-family:"Graphik";.*?\}', "", html, flags=re.S)
        html = re.sub(r'(<style[^>]*>)', r"\1\n" + block, html, count=1)

    open(dst, "w", encoding="utf-8").write(html)

    # verify self-contained
    leaks = [m for m in re.findall(r'(?:src|href)\s*=\s*["\']([^"\']+)', html)
             if m.startswith("http") or (not m.startswith("#") and not m.startswith("data:"))]
    imports = re.findall(r'@import[^;]+;', html)
    kb = len(html.encode("utf-8")) / 1024
    print(f"embedded {len(rules)} Graphik faces -> {dst}  ({kb:.0f} KB)")
    if leaks or imports:
        print("WARNING: possible external references:", leaks[:5], imports[:3])
    else:
        print("self-contained OK: no external src/href/@import")

if __name__ == "__main__":
    main()
