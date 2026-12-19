# derive

A local trainer for competitive programming where results are derived, not told.

- **Chains.** A chain is a run of small questions, each checked by the app. You are not told where it leads; the name of the result appears only when the last step is right ("you have just derived Fermat's little theorem"). A wrong answer never opens the next question, and a nudge is always a smaller question, never the answer.
- **Hard parts.** Every chain ends with questions where nothing points at the idea: count the reachable states, classify every n, solve a contest-level instance. A "Skip the warm-up" link jumps straight to them.
- **The map.** 95 ideas and the connections between them. An idea has no name on the map until you have derived it; a connection is explained only when both ends are derived.
- **Puzzles.** Short single-question puzzles on invariants, games and bits, each with one checked answer and the reason shown afterwards.
- **Real problems.** Recent Codeforces problems rated 1600 to 2500, handed out with no topic. Writing down your approach first is optional; a solve counts only when the judge accepted it, read from your public submission list.
- **Contest mode.** A past Codeforces round against the clock for one to three handles, scored the ICPC way, with help locked while it runs, labels for every wrong submission afterwards, and an upsolve list.
- **Sit with a tutor.** A timed sitting: you say what you want from the day, the tutor plans it out of what the app has, talks with you throughout, watches every answer and judged program, tells you when to change tack and calls the breaks. The watching is rules on your own machine; the talking is optional and runs through a local `codex` command.
- **A tutor on request.** "Ask a tutor" builds a prompt for exactly where you are, to paste into ChatGPT or, optionally, to run through a local Codex command. While something is unfinished the tutor is told to lead with questions only.
- **Evidence.** Derived, applied, recognised cold, and combined are counted separately. An idea you needed help with comes back later inside a different problem.

## Run

Needs Python 3.11+ and a C++ compiler. Nothing to install.

- **macOS:** works as is (this is where it is tested).
- **Linux:** also install `bubblewrap`; the judge uses it to sandbox your code and refuses to run without it. Not tested as much as macOS.
- **Windows:** double-click `launch.bat` (or run it in a terminal). You need Python 3.11 or newer and a C++ compiler on your PATH: install MinGW-w64, for example through MSYS2 or WinLibs, so that `g++ --version` works in a new terminal. There is no sandbox on Windows: your program runs directly in a scratch folder with a time limit, and the memory limit is not enforced. Written for Windows but not yet tested on one; WSL with the Linux line is the proven route.

```sh
git clone https://github.com/vansvan17/derive
cd derive
```

```sh
./launch.sh
```

It opens http://127.0.0.1:8770 and listens on this computer only. `--port N`, `--no-browser` and `--data FOLDER` are accepted. Your record is one SQLite file in `.data/`.

## Where your data lives

Nothing leaves your computer except the calls listed below, and there is no account and no server.

- **The course** (ideas, chains, puzzles, problems) is plain JSON under `content/`, in this repository.
- **Your record** (answers, proofs, attempts, contest runs, settings) is one SQLite file, `.data/learner.db`, next to the code. It is ignored by git, so it is never committed or pushed. Copy that file to back it up or move it to another computer; delete it to start again; `--data FOLDER` keeps a separate record somewhere else.
- **Outgoing calls**: your public submission list on Codeforces or AtCoder (only the handle you typed is sent); and, only if you switch them on in Settings, the local `claude` command for proof grading and the local `codex` command for the tutor.

## What is in it now

| Part | State |
|---|---|
| Today | three ideas a day from the atlas: an easy one, a medium one and one that is hard to spot (subtle, never heavy machinery), each with its card and the Codeforces problems that rest on it; an unfinished idea is owed the next day; contest days count as full, and an upsolve list sits beside it |
| Map | 104 ideas in 13 areas, every one with a chain |
| Chains | 163: 104 on the map, 23 for CSES dynamic programming, 26 for the AtCoder Educational DP contest, 10 ways of thinking; each has a hard part |
| Puzzles | 203, in seven sets |
| Real problems | 126 from Codeforces, rated 1600 to 2500, each read with its editorial before being added |
| Toolbox | 300 standard techniques, each with a task you write against the local judge |
| Code | 191 tasks judged on this computer: 161 short ones (four interactive, where your program talks with the judge) and a 30-task implementation ladder of long, exact statements with no trick, from sorting records to a spreadsheet |
| Implementation | 128 timed drills where the idea is given and only the code is trained; each is judged here, the page names the next one, and a drill comes back on later days until it is under its target |
| Think it up | 19 problems that need an idea of your own, in five rungs, 32 problems to use a way of thinking on, and 6 twists where the obvious way is blocked; each shows how it could have been found once you are through it |
| Study mode | the other way in: an idea atlas of 114 cards (when to think of it, the idea, a small worked example, the trap), a "show me the code" button on tasks and Toolbox pages, and "study it" on real problems; whatever was read comes back days later to be recalled or rewritten unaided, and none of it counts as cold |
| Advanced | one list of 78 hard topics by area: where each is taught here and how far you are; every one is written |
| Predictions | 48 original problems in the style of an ICPC regional (guesses, not real problems) |
| Break it | 14 wrong programs to find a failing input for |
| Proof grading | optional, through the Claude Code command on this machine; off until switched on in Settings |

## Checking the content

```sh
python3 tools/verify_content.py            # every stored answer recomputed by brute force
python3 tools/verify_content.py --links    # also re-read each problem's page and rating
python3 -m unittest discover -s tests
```

Every machine-checked step carries its own brute-force `verify` code; the verifier fails if the stored answer differs, if the checker rejects it, or if the checker accepts a wrong one. A chain that names its result before the end is a fault.

## Layout

```text
content/ideas.json, links.json     the map
content/chains/<idea>.json         one chain per idea
content/puzzles.json               the puzzle sets
content/practice.json              CSES tasks offered after a chain
content/problems.json              real problems (linked, never copied)
derive/checks.py                   answer checking (numbers, lists, formulas, counterexamples)
derive/evidence.py                 the four kinds of evidence, the working level, returns
derive/grader.py                   proof grading through the local claude command
derive/sync.py                     reading public submission lists (Codeforces, AtCoder)
derive/runner.py                   sandboxed runs of your code
derive/contest.py                  contest mode: timing and ICPC scoring from the judge
derive/tutor.py                    tutor prompts, and the optional local codex call
derive/session.py                  a sitting with the tutor: what to do next, when you are stuck, when to break
derive/web.py, derive/static/      the local server and pages
```

The front-end bundles in `derive/static/vendor/` (editor, maths) are built with `npm install && npm run build`; Node is needed only to rebuild them.

## Licence

MIT. See `LICENSE`.
