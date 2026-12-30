"""Make the printable contest notebook from templates/full.cpp and say how many pages it takes.

The onsite rule (Amritapuri, 2026-27): up to 25 single-sided A4 pages per team, 12-point Times New Roman,
margins of at least 2.5 cm on all sides. Print before travelling: there is no printing at the site. This script lays the template out in
exactly that format, so the page count it prints is the one that matters.

  python3 tools/print_template.py                      # the printed copy: BASIC and ADVANCED below are left out
  python3 tools/print_template.py --keep Flow TwoSat   # put some of them back
  python3 tools/print_template.py --drop Sparse        # leave out more (names of functions or structs)
  python3 tools/print_template.py --all                # the whole template
  python3 tools/print_template.py --python             # add the Python quick reference at the end
  python3 tools/print_template.py --compact            # closing braces go on the line above (same code, less paper)

Writes templates/print/notebook.html (open it in Chrome and print, margins "None": the page already has them)
and, when Google Chrome is installed, templates/print/notebook.pdf.
"""
import argparse, html, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 25
# Left out of the printed copy (19 Dec). templates/full.cpp itself keeps everything.
# Basic: the team types these from memory. All number theory stays, basic or not.
BASIC = ['prefix', 'firstTrue', 'bfs', 'gridBfs', 'components', 'topo', 'knapsack01', 'slidingWindow']
# Too advanced for the problems this team is aiming at.
ADVANCED = ['AhoCorasick', 'suffixArray', 'lcpArray', 'ntt', 'convolve', 'gaussMod', 'gaussDouble', 'Flow', 'MCMF',
            'HLD', 'Centroid', 'NearestMarked', 'distinctColours', 'TwoSat', 'eulerDirected', 'eulerUndirected',
            'bellmanFord', 'negativeCycle', 'LiChao', 'Lazy', 'closestPair', 'inPolygon']
# With --starter the team's own versions of these are printed (templates/team.cpp), so the template's copies stay off
# the paper (30 Dec). prefixFunction stays: three other printed functions call it. Seg stays when HLD is kept.
TEAM_HAS = ['DSU', 'Seg', 'mo', 'Sparse', 'Fenwick']
# Unlikely for this contest's style (observation, constructive, number theory, counting): cut 30 Dec to make room.
UNLIKELY = ['scc', 'condense', 'Bridges', 'segInter', 'onSeg', 'convexHull', 'area2', 'minRotation', 'kmpAutomaton',
            'necklaces']
DROP_SECTIONS = ['15']          # the main() skeleton
CHROME = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
          r'C:\Program Files\Google\Chrome\Application\chrome.exe', '/usr/bin/google-chrome']
HEAD = re.compile(r'^// -{10,} (\S+)\. (.+?) -+$')
# the first line of a top-level function or struct
ITEM = re.compile(r'^(?:template\s*<[^>]*>\s*)?(?:static |inline |const )*(?:struct\s+(\w+)|[\w:<>,\s\*&]+?\s+\**&?(\w+)\s*\()')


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


def items(lines):
    """Split one section's lines into (name, lines). An item is a top-level function or struct together with
    the comment lines directly above it; it runs until the next item's comment starts. Lines before the first
    item (the section heading, constants) get the name ''."""
    starts = []
    for i, line in enumerate(lines):
        if not line or line[0] in ' /#}' or line.startswith('using ') or line.startswith('const '):
            continue
        m = ITEM.match(line)
        if not m:
            continue
        j = i
        while j > 0 and lines[j - 1].startswith('//') and not HEAD.match(lines[j - 1]):
            j -= 1
        # a helper with no comment of its own belongs to the item above it
        if j == i and starts and i > 0 and lines[i - 1].strip():
            continue
        starts.append((j, m.group(1) or m.group(2)))
    out = [('', lines[:starts[0][0]])] if starts else [('', lines)]
    for k, (j, name) in enumerate(starts):
        end = starts[k + 1][0] if k + 1 < len(starts) else len(lines)
        out.append((name, lines[j:end]))
    return out


def page_count(pdf):
    """Count pages by the page objects in the PDF Chrome wrote."""
    return len(re.findall(rb'/Type\s*/Page[^s]', pdf.read_bytes()))


SUBHEAD = re.compile(r'^\s*(?://|#) -{3,} (.+?) -{3,}\s*$')          # "# --- dict ---", "// ---------- C++ STARTER ... ----------"
LABEL = re.compile(r"^(\s*)([A-Z][A-Z ]{2,}[A-Z?](?=[ .?(:]|$)|[A-Z][A-Za-z0-9 ()>,/'-]{1,40}?:(?= ))")


def split_comment(line, mark):
    """Where the comment starts on a line (-1 if none), skipping marks inside quotes."""
    quote = ''
    i = 0
    while i < len(line):
        c = line[i]
        if quote:
            if c == '\\': i += 1
            elif c == quote: quote = ''
        elif c in '"\'':
            # a quote between digits is a digit separator (1'000'000), not a string
            if not (c == "'" and i > 0 and line[i - 1].isalnum() and i + 1 < len(line) and line[i + 1].isdigit()):
                quote = c
        elif line.startswith(mark, i):
            return i
        i += 1
    return -1


KEYWORDS = {'//': set('int long double char bool void auto const static struct class template typename using namespace return if else for while do break continue '
                      'switch case default true false nullptr sizeof operator signed unsigned inline constexpr this new delete public private typedef float short'.split()),
            '#': set('def return if elif else for while in not and or is None True False import from as lambda pass break continue class try except finally '
                     'with yield global nonlocal assert del raise'.split())}
TOKEN = {'//': re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])\'|[A-Za-z_]\w*'),
         '#': re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|[A-Za-z_]\w*')}


def paint(code, mark, colour):
    """Code -> HTML; with colour, keywords and strings get a class."""
    if not colour:
        return html.escape(code)
    if mark == '//' and code.lstrip().startswith('#'):
        return '<span class="p">' + html.escape(code) + '</span>'         # preprocessor line
    out, at = [], 0
    for m in TOKEN[mark].finditer(code):
        out.append(html.escape(code[at:m.start()]))
        tok = m.group(0)
        if tok[0] in '"\'':
            out.append('<span class="s">' + html.escape(tok) + '</span>')
        elif tok in KEYWORDS[mark]:
            out.append('<span class="k">' + html.escape(tok) + '</span>')
        else:
            out.append(html.escape(tok))
        at = m.end()
    out.append(html.escape(code[at:]))
    return ''.join(out)


def render(lines, mark, colour=False):
    """Lines of code -> HTML. Section titles become bold headings with a rule, comments are italic, a section
    that is only notes (no code) is printed as plain text without the comment marks, and a line too long for the
    column wraps with a hanging indent so it cannot be mistaken for a new line."""
    # which lines belong to a notes-only section
    notes, start = set(), None
    bounds = [i for i, l in enumerate(lines) if HEAD.match(l) or SUBHEAD.match(l)] + [len(lines)]
    for a, b in zip(bounds, bounds[1:]):
        inner = [l for l in lines[a + 1:b] if l.strip()]
        if len(inner) >= 4 and all(l.lstrip().startswith(mark) for l in inner):
            notes.update(range(a + 1, b))
    # in notes, a sentence cut by the source line length runs on: join an indented line to the one before it
    # unless that one ended its sentence
    lines, joined, notes2 = list(lines), [], set()
    for i, line in enumerate(lines):
        if i in notes and i - 1 in notes and joined and line.strip():
            text, prev = line.lstrip()[len(mark):], joined[-1].rstrip()
            if not text.startswith('$') and not prev.lstrip().startswith(mark + '$') and text.startswith('  ') and prev.strip() and not prev.endswith(('.', '.)')):
                joined[-1] = prev + ' ' + text.strip()
                continue
        if i in notes: notes2.add(len(joined))
        joined.append(line)
    lines, notes = joined, notes2
    # a block of 4 or more comment lines inside a code section (the bit tricks, a how-to-use list) is also notes:
    # printed line for line as plain text, without the comment marks
    plain, run = set(), []
    for i, line in enumerate(lines + ['']):
        full = (i < len(lines) and i not in notes and line.startswith(mark) and not HEAD.match(line) and not SUBHEAD.match(line)
                and not line.startswith(mark + ' USE WHEN: '))
        if full:
            run.append(i)
        else:
            if len(run) >= 4: plain.update(run)
            run = []
    out = []
    for i, line in enumerate(lines):
        if i in plain:
            text = line[len(mark):]
            text = text[1:] if text.startswith(' ') else text
            if not text.strip():
                out.append('<div class="g"></div>')
                continue
            lead = len(text) - len(text.lstrip(' '))
            lm = LABEL.match(text)
            body = (html.escape(lm.group(1)) + '<b>' + html.escape(lm.group(2)) + '</b>' + html.escape(text[lm.end():])) if lm else html.escape(text)
            pad = lead * 0.25 + 1.2
            out.append(f'<div class="n" style="padding-left:{pad:.2f}em;text-indent:-{pad:.2f}em">{body}</div>')
            continue
        m, sm = HEAD.match(line), SUBHEAD.match(line)
        if m or sm:
            out.append('<div class="h">' + html.escape(f'{m.group(1)}. {m.group(2)}' if m else sm.group(1)) + '</div>')
            continue
        if not line.strip():
            out.append('<div class="g"></div>')
            continue
        if i in notes and line.lstrip().startswith(mark + '$'):
            # a line of a script inside the notes: printed as it must be typed
            text = line.lstrip()[len(mark) + 2:]
            lead = len(text) - len(text.lstrip(' '))
            pad = lead * 0.25 + 2.7
            out.append(f'<div class="c" style="padding-left:{pad:.2f}em;text-indent:-1.5em">{paint(text, "#", colour)}</div>')
            continue
        if i in notes:
            text = line.lstrip()[len(mark):]
            text = text[1:] if text.startswith(' ') else text
            lead = len(text) - len(text.lstrip(' '))
            # several facts were packed on one line with " | " between them: on paper each gets its own line
            for k, part in enumerate(text.split(' | ')):
                part = part.rstrip(' |')
                if not part.strip():
                    continue
                if k:
                    part = ' ' * max(lead, 2) + part.strip()
                plead = len(part) - len(part.lstrip(' '))
                lm = LABEL.match(part)
                body = (html.escape(lm.group(1)) + '<b>' + html.escape(lm.group(2)) + '</b>' + html.escape(part[lm.end():])) if lm else html.escape(part)
                pad = plead * 0.25 + 1.2
                out.append(f'<div class="n" style="padding-left:{pad:.2f}em;text-indent:-{pad:.2f}em">{body}</div>')
            continue
        lead = len(line) - len(line.lstrip(' '))
        pad = lead * 0.25 + 1.5
        c = split_comment(line, mark)
        # a comment after code was lined up with spaces for the screen: on paper two spaces are enough
        code = line[:c].rstrip() + '  ' if c > 0 and line[:c].strip() else line[:max(c, 0)]
        if line.startswith(mark + ' USE WHEN: '):
            body = '<span class="u"><b>Use when:</b> ' + html.escape(line[len(mark) + 11:]) + '</span>'
        else:
            body = paint(line, mark, colour) if c < 0 else paint(code, mark, colour) + '<i>' + html.escape(line[c:]) + '</i>'
        out.append(f'<div style="padding-left:{pad:.2f}em;text-indent:-{pad:.2f}em">{body}</div>')
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--all', action='store_true', help='print the whole template, nothing left out')
    ap.add_argument('--keep', nargs='*', default=[], help='names to put back')
    ap.add_argument('--columns', type=int, choices=[1, 2], default=1, help='columns per page; the rule allows at most two')
    ap.add_argument('--mono', action='store_true', help='print the code in a monospace font, which the rule allows at 12 points')
    ap.add_argument('--drop', nargs='*', default=[], help='more names to leave out')
    ap.add_argument('--python', action='store_true', help='add the Python quick reference (templates/python.py) at the end')
    ap.add_argument('--starter', action='store_true', help="put the team's starter files first (templates/starter.cpp, and starter.py with --python)")
    ap.add_argument('--color', action='store_true', help='coloured headings, comments, keywords and strings')
    ap.add_argument('--compact', action='store_true', help='put a closing brace on the end of the line above it (saves paper, same code)')
    args = ap.parse_args()
    drop = set() if args.all else (set(BASIC) | set(ADVANCED) | set(UNLIKELY) | set(args.drop)) - set(args.keep)
    drop_secs = set() if args.all else set(DROP_SECTIONS)
    secs = sections((ROOT / 'templates' / 'full.cpp').read_text())

    def build(drop):
        kept, found, report = [], set(), []
        for num, title, lines in secs:
            if num in drop_secs:
                report.append(f'  left out section {num} ({title})')
                continue
            left = []
            for name, chunk in items(lines):
                if name in drop:
                    found.add(name)
                    left.append(name)
                else:
                    kept.extend(chunk)
            if left and all(name in drop for name, _ in items(lines) if name):
                # every function of the section is gone: drop its heading and notes too
                del kept[len(kept) - sum(len(c) for n, c in items(lines) if n not in drop):]
            report.append(f'  {num:>4}  {title}' + (('   [left out: ' + ', '.join(left) + ']') if left else ''))
        if drop - found:
            sys.exit('not found in the template: ' + ' '.join(sorted(drop - found)))
        if not args.all:
            # the long list of sections at the top is for the screen, not for paper
            first = next(i for i, l in enumerate(kept) if l.startswith('#include'))
            kept = kept[first:]
        if args.compact:
            # a line that is only "}" or "};" moves up onto the line before it, unless that line ends in a comment,
            # is a preprocessor line or is empty. The code is the same; only the layout changes.
            packed = []
            for line in kept:
                s = line.strip()
                prev = packed[-1] if packed else ''
                if s in ('}', '};') and prev.strip() and '//' not in prev and not prev.lstrip().startswith('#') and not prev.rstrip().endswith('\\'):
                    packed[-1] = prev + ' ' + s
                else:
                    packed.append(line)
            kept = packed
        return kept, report

    kept, report = build(drop)          # notebook.cpp: the compile check keeps the template's own copies
    shown = kept
    if args.starter and not args.all and (ROOT / 'templates' / 'team.cpp').exists():
        dup = set(TEAM_HAS) - set(args.keep) - ({'Seg'} if 'HLD' not in drop else set())
        shown, report = build(drop | dup)
    body = '\n'.join(kept)
    if args.starter and not args.all:
        # the dbg macro stays off the paper (30 Dec): the team took the debug block out of their own starter too
        i = next((k for k, l in enumerate(shown) if l.startswith('// dbg(x, y)')), None)
        if i is not None:
            j = next(k for k in range(i, len(shown)) if shown[k].startswith('#endif'))
            shown = shown[:i] + shown[j + 1:]
    out = ROOT / 'templates' / 'print'
    out.mkdir(exist_ok=True)
    cpp_lines = list(shown)
    front_lines, py_lines = [], []
    if args.starter:
        front_lines = (ROOT / 'templates' / 'starter.cpp').read_text().rstrip().split('\n')
        team = ROOT / 'templates' / 'team.cpp'
        if team.exists():
            # the team's own routines, as they wrote them. With --compact a line that is only a brace joins the line
            # above it and blank lines go: same code, far fewer lines
            tl = team.read_text().rstrip().split('\n')
            if args.compact:
                packed = []
                for line in tl:
                    st = line.strip()
                    prev = packed[-1] if packed else ''
                    if not st:
                        continue
                    if st in ('{', '}', '};') and prev.strip() and '//' not in prev and not prev.lstrip().startswith('#'):
                        packed[-1] = prev + ' ' + st
                    else:
                        packed.append(line)
                tl = packed
            front_lines += [''] + tl
        # the starter already has the includes and its own INF and MOD: print only what the functions below still need
        first = next(i for i, l in enumerate(cpp_lines) if l.startswith('#include'))
        last = next(i for i, l in enumerate(cpp_lines) if HEAD.match(l))
        need = [l for l in cpp_lines[first:last] if l.startswith('using ll') or l.startswith('using ull') or l.startswith('using pll')]
        cpp_lines = cpp_lines[:first] + ['// ---------- ADD TO THE STARTER (the functions below use these names) ----------'] + need + \
                    ['// INF and MOD come from the starter: set MOD to what the problem says. With the starter, write double, never long double.', ''] + cpp_lines[last:]
    if args.python:
        # the Python reference goes after the C++; its self-test at the bottom is not printed
        py_lines = (ROOT / 'templates' / 'python.py').read_text().split("\nif __name__")[0].rstrip().split('\n')
        if args.starter:
            py_lines = (ROOT / 'templates' / 'starter.py').read_text().rstrip().split('\n') + [''] + py_lines
    font = '"Courier New",Courier,monospace' if args.mono else '"Times New Roman",Times,serif'
    cols = 'column-count:2;column-gap:.7cm;column-rule:.5pt solid #000;' if args.columns == 2 else ''
    page = ('<!doctype html><meta charset="utf-8"><title>Contest notebook</title><style>'
            '@page{size:A4;margin:2.5cm}body{margin:0}'
            f'.b{{font-family:{font};font-size:12pt;line-height:1.07;{cols}}}'
            '.b div{white-space:pre-wrap;overflow-wrap:anywhere}'
            '.h{font-weight:bold;border-top:1pt solid #000;border-bottom:.5pt solid #000;margin:.3em 0 .1em;padding:0;break-after:avoid}'
            '.g{height:.2em}.n{margin-bottom:.05em}'
            + ('.h{color:#0b3d91;border-color:#0b3d91}i{color:#17692e}.n{color:#005f73}.n b{color:#a3151f}.u{color:#b35900}.k{color:#0033b3}.s{color:#9a4b00}.p{color:#6f2c91}.c{color:#333}'
               if args.color else '') +
            '</style><div class="b">' + (render(front_lines, '//', args.color) + '\n' if front_lines else '') + render(cpp_lines, '//', args.color)
            + ('\n' + render(py_lines, '#', args.color) if py_lines else '') + '</div>')
    (out / 'notebook.html').write_text(page)
    (out / 'notebook.cpp').write_text(body + '\n')    # the same text as plain code, to check it still compiles
    print('\n'.join(report))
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
