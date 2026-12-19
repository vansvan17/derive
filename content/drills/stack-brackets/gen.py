import random
def fmt(L): return '%d\n%s\n' % (len(L), '\n'.join(L))
def good(rng, n):  # a random correct string with n pairs
    s = []; st = []; pairs = {'(': ')', '[': ']', '{': '}'}; left = n
    while left or st:
        if left and (not st or rng.random() < 0.5):
            c = rng.choice('([{'); s.append(c); st.append(c); left -= 1
        else: s.append(pairs[st.pop()])
    return ''.join(s)
def small(rng):
    L = []
    for _ in range(rng.randint(1, 5)):
        if rng.random() < 0.5: L.append(good(rng, rng.randint(1, 4)))
        else: L.append(''.join(rng.choice('()[]{}') for _ in range(rng.randint(1, 8))))
    return fmt(L)
def brute(text):
    out = []
    for s in text.split()[1:]:
        while True:
            t = s.replace('()', '').replace('[]', '').replace('{}', '')
            if t == s: break
            s = t
        out.append('YES' if s == '' else 'NO')
    return '\n'.join(out)
def tests():
    rng = random.Random(2); out = []
    out.append(fmt(['([]{})', '([)]', '(()', '())']))             # the sample
    out.append(fmt(['(']))                                        # only an opening bracket
    out.append(fmt([')']))                                        # closing on an empty stack
    out.append(fmt(['())']))                                      # closes once too often, stack empty at the end
    out.append(fmt(['([)]', '{[}]', '(]', '[)']))                 # wrong kinds
    out.append(fmt(['((((', '(()', '()(', '{{}']))                # left over openings
    out.append(fmt(['(((', '()']))                                # a bad string must not leak into the next one
    out.append(fmt(['()', '[]', '{}', '()[]{}', '{[()]}', '{[(])}']))
    out.append(fmt([')(', '][', '}{']))
    for _ in range(3): out.append(small(rng))
    out.append(fmt([good(rng, 100000)]))                          # one long correct string
    out.append(fmt(['('] * 100000 + [')'] * 100000 and ['(' * 99999 + ')' * 99998 + ']']))   # long, wrong at the very end
    out.append(fmt([rng.choice(['()', '(', ')', '[]{', '{()}']) for _ in range(60000)]))
    return out
