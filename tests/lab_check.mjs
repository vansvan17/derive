// Checks the lab's mathematics: node tests/lab_check.mjs (run by the Python test suite too).
// - every rewrite of every operation holds for every move on many random arrays;
// - the search reproduces numbers already checked by brute force in Python (content/discover.json);
// - every claim the contribution grids state, on small grids where every case can be tried.
import {OPERATIONS, REPRESENTATIONS, explore, verdict, quantity, parse, evaluate, changedCells, survey, universe, arrangements, terms, side} from '../derive/static/lab/engine.js';
import {REWRITES, PRESETS, BENCH, GRIDS, IDENTITIES} from '../derive/static/lab/content.js';

const faults = [];
const fail = text => faults.push(text);
let seed = 20261205;
const rand = (lo, hi) => { seed = (seed * 1103515245 + 12345) % 2147483648; return lo + (seed % (hi - lo + 1)); };

// where a move was made: one position, or two packed as 100 * first + second
const where = at => at >= 100 ? {i: Math.floor(at / 100), j: at % 100, l: Math.floor(at / 100), r: at % 100} : {i: at};

// 1. rewrites
const DOMAIN = {'middle-replace': [-9, 9], chips: [0, 4], 'sum-diff': [-5, 5], 'subtract-smaller': [1, 30], 'flip-any-run': [0, 1]};
for (const [op, rw] of Object.entries(REWRITES)) {
  if (!OPERATIONS[op]) { fail(`rewrites for unknown operation ${op}`); continue; }
  for (const [id, form] of Object.entries(rw.forms)) {
    for (const [, to] of form.steps) if (!rw.forms[to]) fail(`${op}/${id}: a step leads to missing form ${to}`);
    let tree;
    try { tree = parse(form.holds); } catch (e) { fail(`${op}/${id}: ${e.message}`); continue; }
    let tried = 0;
    for (let round = 0; round < 300; round++) {
      const n = rand(4, 7), [lo, hi] = DOMAIN[op] || [-9, 9];
      const a = Array.from({length: n}, () => rand(lo, hi));
      for (const m of OPERATIONS[op].moves(a)) {
        tried++;
        const v = evaluate(tree, {a, b: m.b, n, ...where(m.at)});
        if (v !== 1 && v !== true) { fail(`${op}/${id} fails: a=[${a}] move ${m.label} gives [${m.b}]`); round = 1e9; break; }
      }
    }
    if (tried < 100) fail(`${op}/${id}: only ${tried} moves tried`);
  }
  if (!rw.forms[rw.start]) fail(`${op}: no start form`);
}

// 2. anchors already brute-forced in Python
const count = (op, start) => explore(op, start, 5000).states.length;
if (count('middle-replace', [1, 5, 6, 10]) !== 3) fail('middle-replace from 1 5 6 10 should reach 3 arrays (discover d-02)');
if (count('swap-two-apart', [1, 2, 2, 1, 3, 2]) !== 18) fail('swap-two-apart from 1 2 2 1 3 2 should reach 18 rows (discover d-29)');
if (count('reverse-three', [1, 2, 2, 1, 3, 2]) !== 18) fail('reverse-three should reach the same 18 rows');
{ // chips: 4 chips on the middle of 5 points take exactly 5 moves in every order (discover d-01)
  const depth = new Map([['0,0,4,0,0', 0]]), queue = [[0, 0, 4, 0, 0]], ends = new Set();
  while (queue.length) {
    const a = queue.shift(), moves = OPERATIONS.chips.moves(a);
    if (!moves.length) ends.add(depth.get(a.join(',')));
    for (const m of moves) { if (!depth.has(m.b.join(','))) { depth.set(m.b.join(','), depth.get(a.join(',')) + 1); queue.push(m.b); } }
  }
  if (ends.size !== 1 || !ends.has(5)) fail(`chips should always end after 5 moves, got ${[...ends]}`);
}
// the parity contrast of Array Replacement's sample (CF 2252D): the reachable arrays include the expected answer
if (!explore('middle-replace-parity', [100, 108, 114, 118, 120, 5, 7], 5000).states.some(s => s.join() === '100,102,106,112,120,5,7')) fail('middle-replace-parity should reach the sorted-runs answer');
// quantities named in the rewrites behave as the rewrites say, over every reachable state
const v = (op, start, text) => verdict(op, start, quantity(text)).kind;
if (v('chips', [0, 0, 4, 0, 0], 'sum(i,1,n,i*a[i])') !== 'kept') fail('chips: weighted positions should be kept');
if (v('chips', [0, 0, 4, 0, 0], 'sum(i,1,n,i^2*a[i])') !== 'rises') fail('chips: squares should only rise');
if (v('subtract-smaller', [12, 18, 30], 'gcd(i,1,n,a[i])') !== 'kept') fail('subtract-smaller: gcd should be kept');
if (v('subtract-smaller', [12, 18, 30], 'sum(i,1,n,a[i])') !== 'falls') fail('subtract-smaller: total should only fall');
if (v('middle-replace', [1, 5, 6, 10], 'sum(i,1,n,a[i])') !== 'changes') fail('middle-replace: total should change');
if (v('and-or', [5, 3, 12, 8], 'sum(i,1,n,a[i])') !== 'kept') fail('and-or: total should be kept');
if (v('and-or', [5, 3, 12, 8], 'sum(i,1,n,a[i]^2)') !== 'rises') fail('and-or: sum of squares should only rise');
if (Math.max(...explore('and-or', [5, 3, 12, 8]).states.map(quantity('sum(i,1,n,a[i]^2)'))) !== 394) fail('and-or: best sum of squares should be 394 (discover d-25)');
if (v('flip-any-run', [0, 1, 0, 0, 1, 0, 1, 1], 'count(i,1,n-1,a[i] != a[i+1])') !== 'changes') fail('flip-any-run: borders should change');
// the whole-space facts, against numbers brute-forced in Python (discover d-11, d-13, d-29)
{
  const two = survey('swap-two-apart', [1, 2, 2, 1, 3, 2]);
  if (JSON.stringify(two.groups) !== '[[1,3,5],[2,4,6]]' || !two.reversible) fail('swap-two-apart: groups should be odd and even places, and every move undoable');
  if (arrangements([1, 2, 3]) * arrangements([2, 1, 2]) !== 18) fail('arrangements: 6 times 3 should be 18');
  const rot = survey('rotate-three', [1, 2, 3, 4, 5]);
  if (rot.states.length !== 60 || universe('rotate-three', [1, 2, 3, 4, 5]).length !== 120 || rot.reversible) fail('rotate-three: half of the 120 orders, and not undoable by one move');
  const inv = quantity('sum(i,1,n,count(j,i+1,n,a[i] > a[j])) % 2');
  if (rot.states.some(s => inv(s) !== 0)) fail('rotate-three: every reachable order should have an even number of pairs out of order');
  if (survey('flip-three', [1, 0, 0, 1, 1, 0, 0, 1]).distance.get('1,0,0,1,1,0,0,1') !== 4) fail('flip-three: 10011001 should need 4 moves');
  if (survey('flip-any-run', [0, 1, 0, 0, 1, 0, 1, 1]).distance.get('0,1,0,0,1,0,1,1') !== 3) fail('flip-any-run: 01001011 should need 3 moves');
  if (survey('swap-adjacent', [3, 1, 2, 4]).states.length !== 24) fail('swap-adjacent should reach every order');
}
// every preset parses and runs, every bench operation exists and its start is a real state
for (const [, text] of PRESETS) { try { quantity(text)([1, 2, 3]); } catch (e) { fail(`preset ${text}: ${e.message}`); } }
for (const group of BENCH) for (const [op, start] of group.ops) { if (!OPERATIONS[op]) fail(`bench: unknown operation ${op}`); else explore(op, start, 50); }
for (const rep of Object.keys(REPRESENTATIONS)) changedCells([1, 2, 3], [1, 5, 3], rep);
// the parser refuses what it should
for (const bad of ['a[1', 'foo(1)', 'sum(1,2,3)', '2 +', 'a b']) { try { parse(bad); fail(`parser accepted ${bad}`); } catch { /* right */ } }

// 2b. identities: every way of writing it gives the same number on random arrays; listed terms add up to their side
for (const id of IDENTITIES) {
  for (let round = 0; round < 200; round++) {
    const n = rand(3, 7), a = Array.from({length: n}, () => id.digits ? rand(0, 9) : rand(-5, 9));
    const values = id.sides.map(sd => side(sd.expr, a));
    if (values.some(v => Math.abs(v - values[0]) > 1e-9)) { fail(`identity ${id.id}: sides differ on [${a}]: ${values}`); break; }
    for (const sd of id.sides) if (sd.terms && sd.terms.sums !== false) {
      const t = terms(sd.terms, a, 100000), total = t.reduce((x, y) => x + y.value, 0);
      if (Math.abs(total - side(sd.expr, a)) > 1e-9) { fail(`identity ${id.id}: the terms of ${sd.tex} add to ${total}, not ${side(sd.expr, a)}`); round = 1e9; break; }
    }
  }
}

// 3. grid claims, on grids small enough to try every case
function rowsWith(nCols, k) { // every 0/1 row of length nCols with exactly k ones (k null: any nonzero row)
  const out = [];
  for (let mask = 1; mask < 1 << nCols; mask++) { const bits = [...Array(nCols)].map((_, c) => (mask >> c) & 1); if (k === null || bits.reduce((x, y) => x + y) === k) out.push(bits); }
  return out;
}
function oddColumns(nRows, nCols, k) { // the set of possible numbers of odd columns over every grid
  const rows = rowsWith(nCols, k), seen = new Set();
  const walk = (r, cols) => { if (r === nRows) { seen.add(cols.filter(x => x % 2).length); return; } for (const row of rows) walk(r + 1, cols.map((x, c) => x + row[c])); };
  walk(0, Array(nCols).fill(0));
  return seen;
}
{ // coins: with fixed row total k, the number of odd columns has the parity of rows * k; free rows reach every count
  for (const [m, n, k] of [[3, 5, 2], [3, 5, 3], [2, 4, 3]]) {
    const got = oddColumns(m, n, k);
    for (const x of got) if (x % 2 !== (m * k) % 2) fail(`coins ${m}x${n} k=${k}: ${x} odd columns breaks the parity claim`);
  }
  const free = oddColumns(3, 4, null);
  for (let x = 0; x <= 4; x++) if (!free.has(x)) fail(`coins with free rows should reach ${x} odd columns`);
  // the stated grid: 5 moves of 4 on 7 coins reaches 6 odd columns (counts 5,5,5,1,1,1,2 from discover d-17)
  const counts = [5, 5, 5, 1, 1, 1, 2];
  if (counts.reduce((x, y) => x + y) !== 20 || counts.filter(x => x % 2).length !== 6) fail('coins: the example counts are wrong');
}
{ // handshakes: the number of people with an odd count is even
  for (const x of oddColumns(3, 5, 2)) if (x % 2) fail(`handshakes: ${x} odd people`);
}
{ // rounds: lamp c ends on exactly when c is a square
  const grid = GRIDS.find(g => g.id === 'rounds');
  for (let c = 1; c <= grid.nCols; c++) {
    let t = 0; for (let r = 1; r <= grid.nRows; r++) t += grid.fixed(r, c);
    if ((t % 2 === 1) !== Number.isInteger(Math.sqrt(c))) fail(`rounds: lamp ${c}`);
  }
}

if (faults.length) { console.log(faults.join('\n')); process.exit(1); }
console.log(`lab ok: ${IDENTITIES.length} identities, ${Object.values(REWRITES).reduce((s, r) => s + Object.keys(r.forms).length, 0)} rewrites, ${Object.keys(OPERATIONS).length} operations, ${GRIDS.length} grids`);
