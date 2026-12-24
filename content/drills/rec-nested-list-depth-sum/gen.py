import random
def fmt(s): return s + '\n'
def rl(rng, depth, budget):
    # a random nested list as text; budget limits how many items it may have
    items = []
    for _ in range(rng.randint(0, 4)):
        if depth < 5 and rng.random() < 0.4: items.append(rl(rng, depth + 1, budget))
        else: items.append(str(rng.randint(-12, 99)))
    return '[' + ','.join(items) + ']'
def brute(text):
    import re
    s = text.split()[0]; d = 0; tot = 0
    for m in re.finditer(r'\[|\]|-?\d+', s):           # scan the text, keep the current depth
        x = m.group()
        if x == '[': d += 1
        elif x == ']': d -= 1
        else: tot += int(x) * d
    return str(tot)
def tests():
    rng = random.Random(27); out = []
    out.append(fmt('[1,[2,-3],[[4]],[]]'))                          # the sample
    out.append(fmt('[]'))                                           # empty: 0
    out.append(fmt('[7]'))
    out.append(fmt('[-7]'))
    out.append(fmt('[[]]'))
    out.append(fmt('[[],[],[[]]]'))
    out.append(fmt('[123,-4567,[89]]'))                             # multi-digit numbers
    out.append(fmt('[[[[[5]]]]]'))                                  # depth 5
    out.append(fmt('[1,2,3,[4,5,6],7,8]'))                          # items after an inner list
    out.append(fmt('[[1],[2],[3]]'))
    for _ in range(3): out.append(fmt(rl(rng, 1, 0)))
    out.append(fmt('[' * 1000 + '1000000000' + ']' * 1000))         # depth 1000
    out.append(fmt('[' + ','.join(str(rng.randint(-10**9, 10**9)) for _ in range(18000)) + ']'))
    # nested ladder: 1000 levels, each with some numbers, total near 2*10^5 characters
    lvl = 1000; parts = ''; end = ''
    for i in range(lvl): parts += '[' + ','.join(['999999999'] * 15) + ','; end += ']'
    out.append(fmt(parts + '[]' + end))
    return out
