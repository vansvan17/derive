import random
def small(rng):
    return ''.join(rng.choice('ab' if rng.random() < .6 else 'abc') for _ in range(rng.randint(1, 10))) + '\n'
def brute(text):
    s = text.split()[0]; n = len(s); c = 0; b = 0
    for i in range(n):
        for j in range(i, n):
            t = s[i:j + 1]
            if t == t[::-1]: c += 1; b = max(b, j - i + 1)
    return '%d %d' % (c, b)
def tests():
    rng = random.Random(3); out = []
    out.append('abbaca\n')                     # the sample
    out.append('a\n')
    out.append('ab\n')                         # no palindrome longer than 1
    out.append('aa\n')                         # an even centre is the only long one
    out.append('abba\n')
    out.append('racecar\n')                    # odd centre, reaches both ends
    out.append('xabay\n')
    out.append('abcd\n')
    for _ in range(3): out.append(small(rng))
    out.append('a' * 5000 + '\n')              # n(n+1)/2 palindromes, n^2 work
    out.append(''.join(rng.choice('ab') for _ in range(5000)) + '\n')
    out.append('ab' * 2500 + '\n')
    return out
