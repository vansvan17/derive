"""Make the printable contest notebook from templates/full.cpp and say how many pages it takes.

The onsite rule (Amritapuri, 2026-27): up to 25 single-sided A4 pages per team, 12-point Times New Roman,
margins of at least 2.5 cm on all sides. Print before travelling: there is no printing at the site. This script lays the template out in
exactly that format, so the page count it prints is the one that matters.

  python3 tools/print_template.py                 # the whole template
  python3 tools/print_template.py --drop 14h 14g  # leave out sections by their number
  python3 tools/print_template.py --drop-default  # leave out the sections listed in DEFAULT_DROP below

Writes templates/print/notebook.html (open it in Chrome and print, margins "None": the page already has them)
and, when Google Chrome is installed, templates/print/notebook.pdf.
"""
import argparse, html, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 25
# Sections a team aiming at the middle of a regional scoreboard is very unlikely to need on paper.
DEFAULT_DROP = ['13b', '14e', '14g', '14h']
CHROME = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
          r'C:\Program Files\Google\Chrome\Application\chrome.exe', '/usr/bin/google-chrome']
HEAD = re.compile(r'^// -{10,} (\S+)\. (.+?) -+$')


def sections(text):
    """Split the file into (number, title, lines). The part before the first heading is number '1'."""
    out, cur = [], ['1', 'basics', []]
    for line in text.split('\n'):
        m = HEAD.match(line)
        if m:
            out.append(cur)
            cur = [m.group(1), m.group(2), []]
        cur[2].append(line)
    out.append(cur)
    return out


def page_count(pdf):
    """Count pages by the page objects in the PDF Chrome wrote."""
    return len(re.findall(rb'/Type\s*/Page[^s]', pdf.read_bytes()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--drop', nargs='*', default=[])
    ap.add_argument('--drop-default', action='store_true')
    args = ap.parse_args()
    drop = set(args.drop) | (set(DEFAULT_DROP) if args.drop_default else set())
    secs = sections((ROOT / 'templates' / 'full.cpp').read_text())
    unknown = drop - {s[0] for s in secs}
    if unknown:
        sys.exit('no such section: ' + ' '.join(sorted(unknown)))
    kept = [s for s in secs if s[0] not in drop]
    body = '\n'.join('\n'.join(s[2]) for s in kept)
    out = ROOT / 'templates' / 'print'
    out.mkdir(exist_ok=True)
    page = ('<!doctype html><meta charset="utf-8"><title>Contest notebook</title><style>'
            '@page{size:A4;margin:2.5cm}body{margin:0}'
            'pre{font-family:"Times New Roman",Times,serif;font-size:12pt;line-height:1.15;'
            'white-space:pre-wrap;overflow-wrap:anywhere;margin:0}</style><pre>' + html.escape(body) + '</pre>')
    (out / 'notebook.html').write_text(page)
    for s in secs:
        print(('  left out ' if s[0] in drop else '  ') + f'{s[0]:>4}  {len(s[2]):4d} lines  {s[1]}')
    chrome = next((c for c in CHROME if Path(c).exists()), None)
    if not chrome:
        print('Chrome not found: open templates/print/notebook.html and print it to see the page count.')
        return
    with tempfile.TemporaryDirectory() as profile:      # a fresh browser profile, nothing of the user's is touched
        subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--user-data-dir={profile}', f'--print-to-pdf={out / "notebook.pdf"}',
                        (out / 'notebook.html').as_uri()], capture_output=True, timeout=120)
    n = page_count(out / 'notebook.pdf')
    print(f'{n} pages (limit {LIMIT}): ' + ('fits' if n <= LIMIT else f'{n - LIMIT} too many'))


if __name__ == '__main__':
    main()
