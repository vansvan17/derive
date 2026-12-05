/* The lab's mathematics, with no page code, so node can test it (tests/lab_check.mjs).

   - A small safe expression language for quantities she types: numbers, n, a[i] (1-indexed; a[0] and a[n+1] are 0),
     + - * / % ^, comparisons (give 1 or 0), && ||, abs min max gcd, and sum(i, lo, hi, expr) / count(i, lo, hi, cond)
     with a loop variable. No eval: a hand-written parser.
   - Operations: each lists its moves from a state (an array of whole numbers). Every move says which positions it touched.
   - Representations: other ways to write the same array (gaps, running totals, parity, sorted, boundaries).
   - Search: every state reachable from a start, capped; and whether a quantity stays the same, only goes up, only goes
     down, or changes, over every move between reachable states, with a move that breaks it when it does. */

// ---------- expressions ----------
const TOKEN = /\s*(?:(\d+)|([A-Za-z_][A-Za-z_0-9]*)|(<=|>=|==|!=|&&|\|\||[-+*/%^()[\],<>]))/y;

export function parse(text) {
  const tokens = [];
  TOKEN.lastIndex = 0;
  let at = 0;
  const src = String(text);
  while (at < src.length) {
    if (/^\s*$/.test(src.slice(at))) break;
    TOKEN.lastIndex = at;
    const m = TOKEN.exec(src);
    if (!m) throw new Error(`I cannot read "${src.slice(at, at + 8).trim()}".`);
    tokens.push(m[1] !== undefined ? {k: 'num', v: Number(m[1])} : m[2] !== undefined ? {k: 'name', v: m[2]} : {k: 'op', v: m[3]});
    at = TOKEN.lastIndex;
  }
  let p = 0;
  const peek = () => tokens[p], next = () => tokens[p++];
  const expect = v => { const t = next(); if (!t || t.v !== v) throw new Error(`Expected "${v}".`); };
  const LEVELS = [['||'], ['&&'], ['==', '!=', '<', '<=', '>', '>='], ['+', '-'], ['*', '/', '%']];
  function binary(level) {
    if (level === LEVELS.length) return power();
    let left = binary(level + 1);
    while (peek() && peek().k === 'op' && LEVELS[level].includes(peek().v)) {
      const op = next().v;
      left = {k: 'bin', op, l: left, r: binary(level + 1)};
    }
    return left;
  }
  function power() {
    const base = unary();
    if (peek() && peek().v === '^') { next(); return {k: 'bin', op: '^', l: base, r: power()}; }
    return base;
  }
  function unary() {
    if (peek() && peek().v === '-') { next(); return {k: 'neg', x: unary()}; }
    return atom();
  }
  function atom() {
    const t = next();
    if (!t) throw new Error('The expression ends too early.');
    if (t.k === 'num') return {k: 'num', v: t.v};
    if (t.v === '(') { const e = binary(0); expect(')'); return e; }
    if (t.k === 'name') {
      if (peek() && peek().v === '[') { next(); const idx = binary(0); expect(']'); return {k: 'index', name: t.v, idx}; }
      if (peek() && peek().v === '(') {
        next();
        const args = [];
        if (peek() && peek().v !== ')') { args.push(binary(0)); while (peek() && peek().v === ',') { next(); args.push(binary(0)); } }
        expect(')');
        // a loop: sum, count or prod, or min / max / gcd when called as (i, from, to, expression)
        if (['sum', 'count', 'prod'].includes(t.v) || (['min', 'max', 'gcd'].includes(t.v) && args.length === 4 && args[0].k === 'name')) {
          if (args.length !== 4 || args[0].k !== 'name') throw new Error(`${t.v} needs (i, from, to, expression).`);
          return {k: 'loop', fn: t.v, v: args[0].v, lo: args[1], hi: args[2], body: args[3]};
        }
        if (!['abs', 'min', 'max', 'gcd'].includes(t.v)) throw new Error(`I do not know the function "${t.v}".`);
        return {k: 'call', fn: t.v, args};
      }
      return {k: 'name', v: t.v};
    }
    throw new Error(`Unexpected "${t.v}".`);
  }
  const tree = binary(0);
  if (p !== tokens.length) throw new Error(`Unexpected "${tokens[p].v}".`);
  return tree;
}

const gcd2 = (x, y) => { x = Math.abs(x); y = Math.abs(y); while (y) [x, y] = [y, x % y]; return x; };
const mod = (x, m) => { if (m === 0) throw new Error('Division by zero.'); const r = x % m; return r < 0 ? r + Math.abs(m) : r; };

/* Evaluate a parsed expression. env holds arrays (a, b) and numbers (n, i, ...). Out-of-range indices read as 0. */
export function evaluate(tree, env, budget = {steps: 200000}) {
  if (--budget.steps < 0) throw new Error('That takes too long to work out.');
  switch (tree.k) {
    case 'num': return tree.v;
    case 'neg': return -evaluate(tree.x, env, budget);
    case 'name':
      if (!(tree.v in env) || Array.isArray(env[tree.v])) throw new Error(`"${tree.v}" is not a number here.`);
      return env[tree.v];
    case 'index': {
      const arr = env[tree.name];
      if (!Array.isArray(arr)) throw new Error(`"${tree.name}" is not an array here.`);
      const i = evaluate(tree.idx, env, budget);
      return i >= 1 && i <= arr.length ? arr[i - 1] : 0;
    }
    case 'call': {
      const xs = tree.args.map(x => evaluate(x, env, budget));
      if (tree.fn === 'abs') return Math.abs(xs[0]);
      if (tree.fn === 'min') return Math.min(...xs);
      if (tree.fn === 'max') return Math.max(...xs);
      return xs.reduce(gcd2, 0);
    }
    case 'loop': {
      const lo = evaluate(tree.lo, env, budget), hi = evaluate(tree.hi, env, budget);
      if (hi - lo > 500) throw new Error('A sum over more than 500 terms is too long here.');
      const vals = [];
      for (let j = lo; j <= hi; j++) vals.push(evaluate(tree.body, {...env, [tree.v]: j}, budget));
      if (tree.fn === 'sum') return vals.reduce((x, y) => x + y, 0);
      if (tree.fn === 'prod') return vals.reduce((x, y) => x * y, 1);
      if (tree.fn === 'count') return vals.filter(Boolean).length;
      if (tree.fn === 'gcd') return vals.reduce(gcd2, 0);
      if (!vals.length) throw new Error(`${tree.fn} over nothing.`);
      return tree.fn === 'min' ? Math.min(...vals) : Math.max(...vals);
    }
    case 'bin': {
      const l = evaluate(tree.l, env, budget), r = evaluate(tree.r, env, budget);
      switch (tree.op) {
        case '+': return l + r; case '-': return l - r; case '*': return l * r;
        case '/': if (r === 0) throw new Error('Division by zero.'); return l / r;
        case '%': return mod(l, r);
        case '^': if (r < 0 || r > 60) throw new Error('Powers from 0 to 60 only.'); return l ** r;
        case '==': return +(l === r); case '!=': return +(l !== r);
        case '<': return +(l < r); case '<=': return +(l <= r); case '>': return +(l > r); case '>=': return +(l >= r);
        case '&&': return +(l && r); case '||': return +(l || r);
      }
    }
  }
  throw new Error('I cannot work that out.');
}

/* A quantity of an array: a function from the array to a number. */
export function quantity(text) {
  const tree = parse(text);
  return a => evaluate(tree, {a, n: a.length});
}

// ---------- operations ----------
/* Each operation: moves(a) gives [{at, label, b, touched}] where b is the new array and touched the positions (1-based) it changed. */
const set = (a, changes) => { const b = a.slice(); for (const [i, v] of changes) b[i - 1] = v; return b; };

export const OPERATIONS = {
  'middle-replace': {
    name: 'Replace a middle number', rule: 'Pick $i$ with $1 < i < n$: $a_i \\to a_{i-1} + a_{i+1} - a_i$.',
    moves: a => range(2, a.length - 1).map(i => ({at: i, label: `at ${i}`, b: set(a, [[i, a[i - 2] + a[i] - a[i - 1]]]), touched: [i]})),
  },
  'middle-replace-parity': {
    name: 'Replace a middle number, only when its neighbours have the same parity',
    rule: 'Pick $i$ with $1 < i < n$ and $a_{i-1} \\equiv a_{i+1} \\pmod 2$: $a_i \\to a_{i-1} + a_{i+1} - a_i$.',
    moves: a => range(2, a.length - 1).filter(i => mod(a[i - 2] - a[i], 2) === 0).map(i => ({at: i, label: `at ${i}`, b: set(a, [[i, a[i - 2] + a[i] - a[i - 1]]]), touched: [i]})),
  },
  'add-right': {
    name: 'Add the right neighbour', rule: 'Pick $i < n$: $a_i \\to a_i + a_{i+1}$.',
    moves: a => range(1, a.length - 1).map(i => ({at: i, label: `at ${i}`, b: set(a, [[i, a[i - 1] + a[i]]]), touched: [i]})),
  },
  'chips': {
    name: 'Chips spread out', rule: '$a_i$ is the number of chips on point $i$. Pick $i$ with $1 < i < n$ and $a_i \\ge 2$: $a_i \\to a_i - 2$, and one chip each to $i - 1$ and $i + 1$.',
    moves: a => range(2, a.length - 1).filter(i => a[i - 1] >= 2).map(i => ({at: i, label: `at ${i}`, b: set(a, [[i - 1, a[i - 2] + 1], [i, a[i - 1] - 2], [i + 1, a[i] + 1]]), touched: [i - 1, i, i + 1]})),
  },
  'swap-two-apart': {
    name: 'Swap two places apart', universe: 'perms', rule: 'Pick $i \\le n - 2$: swap $a_i$ and $a_{i+2}$.',
    moves: a => range(1, a.length - 2).map(i => ({at: i, label: `${i} and ${i + 2}`, b: set(a, [[i, a[i + 1]], [i + 2, a[i - 1]]]), touched: [i, i + 2]})),
  },
  'reverse-three': {
    name: 'Reverse a block of three', universe: 'perms', rule: 'Pick $i \\le n - 2$: reverse $a_i, a_{i+1}, a_{i+2}$.',
    moves: a => range(1, a.length - 2).map(i => ({at: i, label: `${i} to ${i + 2}`, b: set(a, [[i, a[i + 1]], [i + 1, a[i]], [i + 2, a[i - 1]]]), touched: [i, i + 1, i + 2]})),
  },
  'flip-three': {
    name: 'Flip three in a row', universe: 'bits', target: a => a.every(x => x === 0), targetName: 'all zeros', rule: 'The array holds 0s and 1s. Pick $i \\le n - 2$: flip $a_i, a_{i+1}, a_{i+2}$ (0 and 1 swap).',
    moves: a => range(1, a.length - 2).map(i => ({at: i, label: `${i} to ${i + 2}`, b: set(a, [[i, 1 - a[i - 1]], [i + 1, 1 - a[i]], [i + 2, 1 - a[i + 1]]]), touched: [i, i + 1, i + 2]})),
  },
  'flip-any-run': {
    name: 'Flip any run', universe: 'bits', target: a => a.every(x => x === 0), targetName: 'all zeros', rule: 'The array holds 0s and 1s. Pick $l \\le r$: flip every $a_j$ with $l \\le j \\le r$.',
    moves: a => range(1, a.length).flatMap(l => range(l, a.length).map(r => ({at: l * 100 + r, label: `${l} to ${r}`, b: a.map((x, j) => j + 1 >= l && j + 1 <= r ? 1 - x : x), touched: range(l, r)}))),
  },
  'swap-adjacent': {
    name: 'Swap neighbours', rule: 'Pick $i < n$: swap $a_i$ and $a_{i+1}$.', universe: 'perms',
    moves: a => range(1, a.length - 1).map(i => ({at: i, label: `${i} and ${i + 1}`, b: set(a, [[i, a[i]], [i + 1, a[i - 1]]]), touched: [i, i + 1]})),
  },
  'rotate-three': {
    name: 'Rotate three in a row', rule: 'Pick $i \\le n - 2$: $(a_i, a_{i+1}, a_{i+2}) \\to (a_{i+1}, a_{i+2}, a_i)$.', universe: 'perms',
    moves: a => range(1, a.length - 2).map(i => ({at: i, label: `${i} to ${i + 2}`, b: set(a, [[i, a[i]], [i + 1, a[i + 1]], [i + 2, a[i - 1]]]), touched: [i, i + 1, i + 2]})),
  },
  'and-or': {
    name: 'AND and OR of a pair', rule: 'Pick $i < j$: $(a_i, a_j) \\to (a_i \\mathbin{\\&} a_j,\\ a_i \\mathbin{|} a_j)$, bit by bit.',
    moves: a => range(1, a.length).flatMap(i => range(i + 1, a.length).map(j => ({at: i * 100 + j, label: `${i} and ${j}`, b: set(a, [[i, a[i - 1] & a[j - 1]], [j, a[i - 1] | a[j - 1]]]), touched: [i, j]}))).filter(m => m.b.some((x, k) => x !== a[k])),
  },
  'subtract-smaller': {
    name: 'Subtract a smaller one', rule: 'Pick $i \\ne j$ with $a_i < a_j$: $a_j \\to a_j - a_i$.',
    moves: a => range(1, a.length).flatMap(i => range(1, a.length).filter(j => j !== i && a[i - 1] > 0 && a[i - 1] < a[j - 1]).map(j => ({at: i * 100 + j, label: `${j} minus ${i}`, b: set(a, [[j, a[j - 1] - a[i - 1]]]), touched: [j]}))),
  },
  'sum-diff': {
    name: 'Sum and difference of neighbours', rule: 'Pick $i < n$: $(a_i, a_{i+1}) \\to (a_i + a_{i+1},\\ a_i - a_{i+1})$.',
    moves: a => range(1, a.length - 1).map(i => ({at: i, label: `${i} and ${i + 1}`, b: set(a, [[i, a[i - 1] + a[i]], [i + 1, a[i - 1] - a[i]]]), touched: [i, i + 1]})),
  },
};

export function range(lo, hi) { const out = []; for (let i = lo; i <= hi; i++) out.push(i); return out; }

// ---------- representations: the same array written another way ----------
export const REPRESENTATIONS = {
  values: {name: 'The values', of: a => a.slice()},
  gaps: {name: 'Gaps $a_{i+1} - a_i$', of: a => a.slice(1).map((x, k) => x - a[k])},
  totals: {name: 'Running totals $a_1 + \\dots + a_i$', of: a => { let s = 0; return a.map(x => (s += x)); }},
  parity: {name: 'Parity $a_i \\bmod 2$', of: a => a.map(x => mod(x, 2))},
  odd_even: {name: 'Odd places | even places', of: a => [...a.filter((_, k) => k % 2 === 0), '|', ...a.filter((_, k) => k % 2 === 1)]},
  sorted: {name: 'Sorted values', of: a => a.slice().sort((x, y) => x - y)},
  borders: {name: 'Borders: 1 where neighbours differ', of: a => a.slice(1).map((x, k) => +(x !== a[k]))},
  binary: {name: 'Binary', of: a => a.map(x => (x >>> 0).toString(2).padStart(Math.max(1, ...a.map(y => (y >>> 0).toString(2).length)), '0'))},
};

/* Which cells of each representation a move changed: the cells to light up. */
export function changedCells(before, after, rep) {
  const x = REPRESENTATIONS[rep].of(before), y = REPRESENTATIONS[rep].of(after);
  return y.map((v, k) => k).filter(k => x[k] !== y[k]);
}

// ---------- search ----------
const key = a => a.join(',');

/* Every state reachable from start, at most cap of them. Returns {states, edges, cut}. */
export function explore(op, start, cap = 3000) {
  const seen = new Map([[key(start), start]]), queue = [start], edges = [];
  let cut = false;
  while (queue.length) {
    const a = queue.shift();
    for (const m of OPERATIONS[op].moves(a)) {
      edges.push([a, m]);
      const k = key(m.b);
      if (!seen.has(k)) {
        if (seen.size >= cap) { cut = true; continue; }
        if (m.b.some(v => Math.abs(v) > 1e9)) { cut = true; continue; }
        seen.set(k, m.b); queue.push(m.b);
      }
    }
  }
  return {states: [...seen.values()], edges, cut};
}

/* Over every move between reachable states: does the quantity stay, only rise, only fall, or change both ways?
   Gives a breaking move (state, move) for whatever it is not. */
export function verdict(op, start, f, cap = 3000) {
  const {states, edges, cut} = explore(op, start, cap);
  let up = null, down = null;
  for (const [a, m] of edges) {
    const before = f(a), after = f(m.b);
    if (after > before && !up) up = {a, m, before, after};
    if (after < before && !down) down = {a, m, before, after};
    if (up && down) break;
  }
  const kind = !up && !down ? 'kept' : up && down ? 'changes' : up ? 'rises' : 'falls';
  return {kind, states: states.length, cut, up, down};
}

// ---------- the whole space ----------
/* Every array "of the same kind" as the start: all orders of its values, or all 0/1 arrays of its length. Null if the
   operation has no such space or it is too big. */
export function universe(op, start, cap = 5040) {
  const kind = OPERATIONS[op].universe;
  if (kind === 'bits') return start.length <= 12 ? range(0, 2 ** start.length - 1).map(m => start.map((_, k) => (m >> (start.length - 1 - k)) & 1)) : null;
  if (kind !== 'perms') return null;
  const out = [], seen = new Set(), sorted = start.slice().sort((x, y) => x - y);
  const walk = (left, row) => {
    if (out.length > cap) return;
    if (!left.length) { out.push(row); return; }
    const tried = new Set();
    left.forEach((v, k) => { if (tried.has(v)) return; tried.add(v); walk([...left.slice(0, k), ...left.slice(k + 1)], [...row, v]); });
  };
  walk(sorted, []);
  return out.length > cap ? null : out.filter(r => !seen.has(key(r)) && seen.add(key(r)));
}

/* Facts about everything reachable from a start: how many arrays, whether every move can be undone by a move, which
   positions ever interact (groups), and the fewest moves to the target from each reachable array. */
export function survey(op, start, cap = 3000) {
  const {states, edges, cut} = explore(op, start, cap);
  const has = new Set(edges.map(([a, m]) => key(a) + '>' + key(m.b)));
  const reversible = edges.every(([a, m]) => has.has(key(m.b) + '>' + key(a)));
  // positions that some move touches together belong to one group
  const n = start.length, parent = range(0, n);
  const find = x => parent[x] === x ? x : (parent[x] = find(parent[x]));
  for (const [, m] of edges) for (const t of m.touched.slice(1)) parent[find(t - 1)] = find(m.touched[0] - 1);
  const groups = Object.values(range(0, n - 1).reduce((g, k) => ((g[find(k)] ||= []).push(k + 1), g), {}));
  let distance = null;
  const target = OPERATIONS[op].target;
  if (target) {
    // fewest moves to the target: search backwards from every target state over the reversed moves
    distance = new Map();
    const back = new Map();
    for (const [a, m] of edges) { const k = key(m.b); if (!back.has(k)) back.set(k, []); back.get(k).push(a); }
    const queue = states.filter(target);
    for (const t of queue) distance.set(key(t), 0);
    while (queue.length) {
      const b = queue.shift();
      for (const a of back.get(key(b)) || []) if (!distance.has(key(a))) { distance.set(key(a), distance.get(key(b)) + 1); queue.push(a); }
    }
  }
  return {states, cut, reversible, groups, distance};
}

/* Arrangements of the values a group of positions holds, counted with repeats removed: the product over groups is how
   many arrays there would be if each group could be arranged freely and on its own. */
export function arrangements(values) {
  const f = k => (k <= 1 ? 1 : k * f(k - 1));
  const counts = values.reduce((c, v) => c.set(v, (c.get(v) || 0) + 1), new Map());
  return [...counts.values()].reduce((x, c) => x / f(c), f(values.length));
}

export function keyOf(a) { return key(a); }

/* The terms an identity side adds up: every combination of its loop variables, with each term's label and value. */
export function terms(spec, a, cap = 60) {
  const out = [], env0 = {a, n: a.length, s: a.slice().sort((x, y) => x - y)};
  const value = parse(spec.value), loops = spec.loops.map(([v, lo, hi]) => [v, parse(lo), parse(hi)]);
  const walk = (k, env) => {
    if (out.length >= cap) return;
    if (k === loops.length) { out.push({label: spec.label(env), value: evaluate(value, env)}); return; }
    const [v, lo, hi] = loops[k];
    for (let x = evaluate(lo, env); x <= evaluate(hi, env) && out.length < cap; x++) walk(k + 1, {...env, [v]: x});
  };
  walk(0, env0);
  return out;
}

/* The value of one side of an identity on an array (s is the array sorted). */
export function side(expr, a) { return evaluate(parse(expr), {a, n: a.length, s: a.slice().sort((x, y) => x - y)}); }
