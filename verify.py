import re, os, html.parser
from pathlib import Path

errors = []
files = sorted([f for f in os.listdir('.') if f.endswith('.html')])
existing = set(files) | {'assets/css/style.css', 'assets/js/main.js', 'assets/images/logo.png'}

class P(html.parser.HTMLParser):
    VOID = {'br','img','input','meta','link','hr','source','area','base','col','embed','param','track','wbr'}
    SVG  = {'svg','path','rect','circle','line','polyline','polygon','g','defs','use'}
    def __init__(self):
        super().__init__()
        self.tags = []
        self.errors = []
    def handle_starttag(self, t, a):
        if t in self.VOID or t in self.SVG:
            return
        self.tags.append(t)
    def handle_endtag(self, t):
        if t in self.SVG:
            return
        if not self.tags:
            self.errors.append(f'extra </{t}>')
            return
        if self.tags[-1] != t:
            self.errors.append(f'mismatched </{t}> when expecting </{self.tags[-1]}>')
            # try recover: pop until we find it
            if t in self.tags:
                while self.tags and self.tags[-1] != t:
                    self.tags.pop()
                if self.tags: self.tags.pop()
        else:
            self.tags.pop()

print(f"Files: {files}\n")
total_links = 0
for f in files:
    text = Path(f).read_text()
    parser = P()
    try:
        parser.feed(text)
    except Exception as e:
        errors.append(f"{f}: parse error: {e}")
    if parser.tags:
        errors.append(f"{f}: unclosed tags {parser.tags}")
    if parser.errors:
        errors.append(f"{f}: structural errors -> {parser.errors[:3]}")
    for href in re.findall(r'href="([^"]+)"', text):
        if href.startswith(('http', 'mailto:', 'tel:', '#')):
            continue
        target = href.split('#')[0]
        if not target:
            continue
        total_links += 1
        if target not in existing and not Path(target).exists():
            errors.append(f"{f}: broken link -> {href}")
    for src in re.findall(r'src="([^"]+)"', text):
        if src.startswith('http'):
            continue
        if not Path(src).exists():
            if src != 'assets/images/logo.png':
                errors.append(f"{f}: missing src -> {src}")

print(f"Checked {total_links} internal links across {len(files)} pages")
if errors:
    print("\nISSUES:")
    for e in errors:
        print(" -", e)
else:
    print("\nOK - All HTML parses cleanly. All internal links resolve (logo.png is intentionally placeholder).")

print("\nFile sizes:")
for f in files + ['assets/css/style.css', 'assets/js/main.js', 'README.md']:
    if Path(f).exists():
        print(f"  {f:32s} {Path(f).stat().st_size:>7} bytes")
