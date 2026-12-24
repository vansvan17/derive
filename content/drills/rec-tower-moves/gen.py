def fmt(n): return '%d\n' % n
def brute(text):
    # no recursion: the smallest disk moves every odd move in a fixed cycle,
    # every even move is the only legal move that does not use the smallest disk
    n = int(text.split()[0])
    pegs = [list(range(n, 0, -1)), [], []]
    cyc = [0, 2, 1] if n % 2 else [0, 1, 2]            # order the smallest disk visits the pegs
    pos = 0; res = []
    for m in range(1, 2 ** n):
        if m % 2:
            a = cyc[pos]; b = cyc[(pos + 1) % 3]; pos = (pos + 1) % 3
        else:
            s = [p for p in range(3) if pegs[p] and pegs[p][-1] == 1][0]
            x, y = [p for p in range(3) if p != s]
            if not pegs[x]: a, b = y, x
            elif not pegs[y]: a, b = x, y
            elif pegs[x][-1] < pegs[y][-1]: a, b = x, y
            else: a, b = y, x
        pegs[b].append(pegs[a].pop()); res.append('%d %d' % (a + 1, b + 1))
    return '\n'.join([str(len(res))] + res)
def tests():
    out = [fmt(3)]                                                  # the sample
    out.append(fmt(1))                                              # one move: 1 3
    out.append(fmt(2))                                              # spare peg is used
    for n in (4, 5, 6, 7, 8, 9, 10, 12): out.append(fmt(n))
    out.append(fmt(15))
    out.append(fmt(16))                                             # 65535 moves
    return out
