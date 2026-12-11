#!/usr/bin/env python3
"""Replace visible 'Selkirk' brand text with 'Dhiva' without touching
URLs, filenames, or script/style code (so assets keep loading)."""
import re

path = "/Users/dhivakarav/new-try-site/index.html"
html = open(path, encoding="utf-8", errors="replace").read()

# 1) Protect <script> and <style> blocks (contain URLs/code with 'selkirk')
protected = []
def protect(m):
    protected.append(m.group(0))
    return f"\x00P{len(protected)-1}\x00"
html = re.sub(r'<script\b[^>]*>.*?</script>', protect, html, flags=re.S|re.I)
html = re.sub(r'<style\b[^>]*>.*?</style>', protect, html, flags=re.S|re.I)

def repl(seg):
    # case-preserving brand swap, text only
    seg = seg.replace("SELKIRK", "DHIVA")
    seg = seg.replace("Selkirk", "Dhiva")
    seg = seg.replace("selkirk", "dhiva")
    return seg

count = {"text": 0}
out = []
for part in re.split(r'(<[^>]+>)', html):
    if part.startswith("<") and part.endswith(">"):
        # it's a tag: only rebrand alt= and title= attrs (visible-ish), never src/href
        def attr_repl(m):
            return m.group(1) + repl(m.group(2)) + m.group(3)
        part = re.sub(r'(\b(?:alt|title|aria-label|placeholder)\s*=\s*")([^"]*)(")',
                      attr_repl, part, flags=re.I)
        out.append(part)
    else:
        before = part
        part = repl(part)
        if part != before:
            count["text"] += 1
        out.append(part)
html = "".join(out)

# restore protected blocks untouched
html = re.sub(r'\x00P(\d+)\x00', lambda m: protected[int(m.group(1))], html)

open(path, "w", encoding="utf-8").write(html)
print(f"Rebranded text segments: {count['text']}")
# sanity: ensure asset URLs still intact
import subprocess
remaining_urls = len(re.findall(r'selkirk\.com', html))
print(f"selkirk.com asset URLs preserved: {remaining_urls}")
print(f"Visible 'Selkirk' left in text (should be ~0): see check")
