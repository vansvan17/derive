def fmt(n): return '%d\n' % n
def brute(text):
    import itertools
    n = int(text.split()[0]); res = []
    for t in itertools.product('()', repeat=2 * n):       # '(' < ')' so this is dictionary order
        d = 0; ok = True
        for ch in t:
            d += 1 if ch == '(' else -1
            if d < 0: ok = False; break
        if ok and d == 0: res.append(''.join(t))
    return '\n'.join(res)
def tests():
    out = [fmt(3)]                                                  # the sample
    out.append(fmt(1))                                              # just ()
    out.append(fmt(2))
    for n in (4, 5, 6, 7, 8): out.append(fmt(n))
    out.append('7')                                                 # no newline at the end
    out.append(' 8 \n')                                              # stray spaces
    out.append('\n5\n')                                              # blank first line
    out.append(fmt(9))                                              # 4862 lines
    return out
