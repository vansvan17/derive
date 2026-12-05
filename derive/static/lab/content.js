/* What the lab shows: the operations on the workbench with their rewrites, the preset quantities, and the systems of the
   contribution grid. Every rewrite is an equation that tests/lab_check.mjs evaluates on random arrays for every move;
   every grid claim is checked there by trying all grids of a small size. Nothing here is a question. */

/* Rewrites of one move. In an equation, a is the array before the move, b after it; i (and j, or l and r) say where the
   move was made. `holds` is an expression that must come out 1 (true) for every move. `tex` is how it is shown and
   `shows` says, in one or two sentences, what that way of writing it makes visible. `steps` lead to other forms. */
export const REWRITES = {
  'middle-replace': {
    start: 'rule',
    forms: {
      rule: {tex: 'b_i = a_{i-1} + a_{i+1} - a_i', holds: 'b[i] == a[i-1] + a[i+1] - a[i]',
        shows: 'The rule as given: the new value in terms of three old ones. Nothing jumps out yet.',
        steps: [['Subtract $a_{i-1}$ from both sides', 'left-gap'], ['Take both sides away from $a_{i+1}$', 'right-gap'], ['Add $a_i$ to both sides', 'mirror'], ['Add up the whole array before and after', 'total'], ['Look at both sides mod 2', 'parity']]},
      'left-gap': {tex: 'b_i - a_{i-1} = a_{i+1} - a_i', holds: 'b[i] - a[i-1] == a[i+1] - a[i]',
        shows: 'The right side is a gap of the old array: the one just right of $i$. The left side looks like a gap too, if the left neighbour did not move.',
        steps: [['Use that the neighbours did not move: $b_{i-1} = a_{i-1}$', 'gap-swap-left']]},
      'gap-swap-left': {tex: 'b_i - b_{i-1} = a_{i+1} - a_i', holds: 'b[i] - b[i-1] == a[i+1] - a[i]',
        shows: 'Gap to gap: the new gap on the left of $i$ is the old gap on its right. Do the same on the other side and the move turns out to swap two neighbouring gaps.',
        steps: [['Do the same on the right side', 'gap-swap-right']]},
      'right-gap': {tex: 'a_{i+1} - b_i = a_i - a_{i-1}', holds: 'a[i+1] - b[i] == a[i] - a[i-1]',
        shows: 'The new gap on the right of $i$ is the old gap on its left.', steps: [['Use that the neighbours did not move: $b_{i+1} = a_{i+1}$', 'gap-swap-right']]},
      'gap-swap-right': {tex: 'b_{i+1} - b_i = a_i - a_{i-1}', holds: 'b[i+1] - b[i] == a[i] - a[i-1]',
        shows: 'Together with the left side: the two gaps next to $i$ trade places, and every other gap stays. In the gaps, the move is a swap.', steps: []},
      mirror: {tex: 'b_i + a_i = a_{i-1} + a_{i+1}', holds: 'b[i] + a[i] == a[i-1] + a[i+1]',
        shows: 'Old and new value add up to the same as the two neighbours: $a_i$ is reflected about the middle of its neighbours. Doing the move twice gives $a_i$ back.',
        steps: [['Divide both sides by 2', 'midpoint']]},
      midpoint: {tex: '\\frac{a_i + b_i}{2} = \\frac{a_{i-1} + a_{i+1}}{2}', holds: '(b[i] + a[i]) / 2 == (a[i-1] + a[i+1]) / 2',
        shows: 'The midpoint of the old and new value is the midpoint of the neighbours: a reflection, so the move undoes itself.', steps: []},
      total: {tex: '\\sum_j b_j - \\sum_j a_j = a_{i-1} - 2a_i + a_{i+1}', holds: 'sum(j,1,n,b[j]) - sum(j,1,n,a[j]) == a[i-1] - 2*a[i] + a[i+1]',
        shows: 'The total changes by $a_{i-1} - 2a_i + a_{i+1}$, which can be anything: the total is not kept. (That expression is a gap minus a gap.)', steps: []},
      parity: {tex: 'b_i \\equiv a_{i-1} + a_{i+1} + a_i \\pmod 2', holds: '(b[i] - a[i-1] - a[i+1] - a[i]) % 2 == 0',
        shows: 'Mod 2, subtracting $a_i$ is the same as adding it. The new parity is the parity of the three old values together.', steps: []},
    },
  },
  'chips': {
    start: 'rule',
    forms: {
      rule: {tex: 'b_{i-1} = a_{i-1} + 1,\\quad b_i = a_i - 2,\\quad b_{i+1} = a_{i+1} + 1', holds: 'b[i-1] == a[i-1] + 1 && b[i] == a[i] - 2 && b[i+1] == a[i+1] + 1',
        shows: 'The move as given: three counts change.',
        steps: [['Add up the counts before and after', 'count'], ['Weight each point by its position $j$ and add up', 'weighted'], ['Weight each point by $j^2$ and add up', 'squares']]},
      count: {tex: '\\sum_j b_j - \\sum_j a_j = 1 - 2 + 1 = 0', holds: 'sum(j,1,n,b[j]) == sum(j,1,n,a[j])', shows: 'The number of chips is kept. True, and true of almost every moving game.', steps: []},
      weighted: {tex: '\\sum_j j\\,b_j - \\sum_j j\\,a_j = (i-1) - 2i + (i+1) = 0', holds: 'sum(j,1,n,j*b[j]) == sum(j,1,n,j*a[j])',
        shows: 'The total of all positions is kept: one chip goes left by one, one goes right by one.', steps: []},
      squares: {tex: '\\sum_j j^2 b_j - \\sum_j j^2 a_j = (i-1)^2 - 2i^2 + (i+1)^2 = 2', holds: 'sum(j,1,n,j^2*b[j]) - sum(j,1,n,j^2*a[j]) == 2',
        shows: 'It grows by exactly 2 with every move, whatever move. So the number of moves is fixed: (end minus start) divided by 2, in any order.', steps: []},
    },
  },
  'sum-diff': {
    start: 'rule',
    forms: {
      rule: {tex: 'b_i = a_i + a_{i+1},\\quad b_{i+1} = a_i - a_{i+1}', holds: 'b[i] == a[i] + a[i+1] && b[i+1] == a[i] - a[i+1]', shows: 'The move as given. Not a standard trick.',
        steps: [['Add the two new values', 'add'], ['Subtract them', 'sub'], ['Square both and add', 'squares']]},
      add: {tex: 'b_i + b_{i+1} = 2a_i', holds: 'b[i] + b[i+1] == 2*a[i]', shows: 'The new pair adds up to twice the old left value: $a_{i+1}$ has cancelled.', steps: []},
      sub: {tex: 'b_i - b_{i+1} = 2a_{i+1}', holds: 'b[i] - b[i+1] == 2*a[i+1]', shows: 'Their difference is twice the old right value. So the move can be undone by halving: it loses no information.', steps: []},
      squares: {tex: 'b_i^2 + b_{i+1}^2 = 2\\,(a_i^2 + a_{i+1}^2)', holds: 'b[i]^2 + b[i+1]^2 == 2*(a[i]^2 + a[i+1]^2)',
        shows: 'The cross terms $\\pm 2a_ia_{i+1}$ cancel. The pair\'s sum of squares doubles, so the whole sum of squares can only grow (unless the pair is all zero).', steps: []},
    },
  },
  'subtract-smaller': {
    start: 'rule',
    forms: {
      rule: {tex: 'b_j = a_j - a_i \\quad (a_i < a_j)', holds: 'b[j] == a[j] - a[i]', shows: 'The move as given.', steps: [['Compare the gcd of the pair before and after', 'gcd'], ['Add up the whole array', 'total']]},
      gcd: {tex: '\\gcd(b_i, b_j) = \\gcd(a_i, a_j - a_i) = \\gcd(a_i, a_j)', holds: 'gcd(b[i], b[j]) == gcd(a[i], a[j])',
        shows: 'Anything that divides $a_i$ and $a_j$ divides $a_j - a_i$, and back. So the gcd of the whole array is kept.', steps: []},
      total: {tex: '\\sum_k b_k = \\sum_k a_k - a_i', holds: 'sum(k,1,n,b[k]) == sum(k,1,n,a[k]) - a[i]', shows: 'The total falls by $a_i > 0$ every move, so the game must end.', steps: []},
    },
  },
  'flip-any-run': {
    start: 'rule',
    forms: {
      rule: {tex: 'b_k = 1 - a_k \\text{ for } l \\le k \\le r', holds: 'count(k,l,r,b[k] == 1 - a[k]) == r - l + 1', shows: 'The move as given: many values change.',
        steps: [['Compare each pair of neighbours instead of single values', 'borders']]},
      borders: {tex: '[b_k \\ne b_{k+1}] = [a_k \\ne a_{k+1}] \\text{ unless } k = l - 1 \\text{ or } k = r', holds: 'count(k,1,n-1,(k != l-1) && (k != r) && ((b[k] != b[k+1]) != (a[k] != a[k+1]))) == 0',
        shows: 'Inside the run both neighbours flip, so whether they differ stays the same. Only the two borders at the ends of the run can change: one move changes at most 2 borders.', steps: []},
    },
  },
};

/* Ready-made quantities to watch. She can type any other. */
export const PRESETS = [
  ['total', 'sum(i,1,n,a[i])'],
  ['total mod 2', 'sum(i,1,n,a[i]) % 2'],
  ['total mod 3', 'sum(i,1,n,a[i]) % 3'],
  ['positions weighted', 'sum(i,1,n,i*a[i])'],
  ['sum of squares', 'sum(i,1,n,a[i]^2)'],
  ['largest', 'max(i,1,n,a[i])'],
  ['gcd of all', 'gcd(i,1,n,a[i])'],
  ['borders', 'count(i,1,n-1,a[i] != a[i+1])'],
  ['pairs out of order', 'sum(i,1,n,count(j,i+1,n,a[i] > a[j]))'],
  ['alternating sum', 'sum(i,1,n,(-1)^(i+1)*a[i])'],
];

/* The operations on the workbench, in pairs where that teaches: they look alike and behave differently, or look
   different and behave alike. `start` is the array the page opens with. */
export const BENCH = [
  {title: 'Look alike, behave differently', ops: [['middle-replace', [1, 5, 6, 10]], ['middle-replace-parity', [100, 108, 114, 118, 120, 5, 7]]]},
  {title: 'Look different, behave alike', ops: [['swap-two-apart', [1, 2, 2, 1, 3, 2]], ['reverse-three', [1, 2, 2, 1, 3, 2]]]},
  {title: 'Flips: a fixed window, or any run', ops: [['flip-three', [1, 0, 0, 1, 1, 0, 0, 1]], ['flip-any-run', [0, 1, 0, 0, 1, 0, 1, 1]]]},
  {title: 'Things that only go one way', ops: [['chips', [0, 0, 4, 0, 0]], ['subtract-smaller', [12, 18, 30]], ['add-right', [1, 2, 3, 4]]]},
  {title: 'No standard trick', ops: [['sum-diff', [1, 2, 0, 1]], ['and-or', [5, 3, 12, 8]]]},
];

/* The contribution grid: rows are operations (or events), columns are objects; a cell says how often that row touches
   that column. Reading the grid by rows and by columns counts the same thing twice. */
export const GRIDS = [
  {id: 'coins', title: 'Coins turned over', rows: 'move', cols: 'coin', nRows: 5, nCols: 7, rowSum: 4, free: true,
   intro: 'Seven coins, all heads. Each of five moves turns over exactly four different coins. A row is one move; a column is one coin. A coin shows tails when its column total is odd.',
   reads: 'Read by rows: 5 moves times 4 = 20 turns, always. Read by columns: the same 20 turns, shared among the coins, at most 5 per coin. Seven odd columns would add up to an odd number, and 20 is even: at most 6 tails, whatever the moves.'},
  {id: 'coins-any', title: 'Coins, any number per move', rows: 'move', cols: 'coin', nRows: 5, nCols: 7, rowSum: null, free: true,
   intro: 'The same coins, but now a move may turn over any number of coins (at least one). Rows have no fixed total any more.',
   reads: 'With row totals free, the grand total can be odd, and all seven tails become possible. The bound came entirely from the fixed row total.'},
  {id: 'handshakes', title: 'Handshakes at a party', rows: 'handshake', cols: 'person', nRows: 6, nCols: 6, rowSum: 2, free: true,
   intro: 'Six people. Each row is one handshake between two different people. A column total is how many hands that person shook.',
   reads: 'Read by rows: 6 handshakes times 2 hands = 12. Read by columns: the sum of everyone\'s count. So the counts always add to an even number, and the number of people with an odd count is even. Same grid as the coins, different story.'},
  {id: 'rounds', title: 'Rounds and lamps', rows: 'round', cols: 'lamp', nRows: 12, nCols: 12, fixed: (r, c) => +(c % r === 0),
   intro: 'Round $r$ presses every lamp whose number is a multiple of $r$. The grid is fixed: row $r$, column $c$ is 1 when $r$ divides $c$.',
   reads: 'A row total is how many multiples of $r$ there are, about $12 / r$. A column total is how many divisors $c$ has. Lamp $c$ ends on when that is odd: only for $1, 4, 9$, the squares. Counting by rows gives the total presses; counting by columns says which lamps are on.'},
  {id: 'shifts', title: 'Shifts at a café', rows: 'day', cols: 'worker', nRows: 5, nCols: 7, rowSum: 4, free: true,
   intro: 'Seven workers. Each of five days needs exactly four of them. A worker is paid a bonus after an odd number of shifts.',
   reads: 'It is the coin grid with new names: 20 shifts, at most 5 per worker, and at most 6 workers can have an odd count. Recognising the grid is the whole step.'},
];
