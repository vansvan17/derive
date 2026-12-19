# Answers for find/

Reports are from clang on a Mac with `-g -fsanitize=address,undefined`. g++ on Linux words them almost the same.

1. `heap-buffer-overflow 1.cpp:13`. `pre` has n cells but the loop writes `pre[n]`. Fix: `vector<long long> pre(n + 1);`
   Without the sanitizer it printed 18, the right answer: the bug was invisible.
2. `2.cpp:9:25: runtime error: signed integer overflow: 100000 * 99999 cannot be represented in type 'int'`.
   Fix: `1LL * n * (n - 1) / 2`. Without the sanitizer it printed 704982704.
3. `heap-use-after-free`. `s.erase(it)` kills `it`, then `++it` uses it. Fix: `if (...) it = s.erase(it); else ++it;`
   with no `++it` in the `for` line.
4. `heap-buffer-overflow 4.cpp:14`. With `hi = n`, `mid` can be n, so `a[mid]` reads past the end. The loop is also
   the wrong shape for "first position with a[pos] >= x". Fix: `int mid = (lo + hi) / 2; if (a[mid] >= x) hi = mid; else lo = mid + 1;`
5. No tool says anything: nothing illegal happens. `seen` is not cleared between tests, so test 2 thinks it has
   already seen the 1. Fix: clear it at the start of each test (clear only what the test used when the sum of n is
   bounded but the number of tests is large). This kind of bug is found by a stress test with t >= 2, or by the habit
   of asking "what do I carry over from the previous test?".
6. `6.cpp:9:27: runtime error: shift exponent 40 is too large for 32-bit type 'int'`. Fix: `1LL << b`.
   Without the sanitizer it printed 256.
7. `7.cpp:10:22: runtime error: index -31 out of bounds for type 'int[26]'`. 'B' - 'a' is negative. Fix: lower the
   letter first (`tolower`) or skip letters that are not lowercase. Without the sanitizer it printed 3, which
   happens to be right, while writing to memory outside the array.
8. `heap-buffer-overflow 8.cpp:12` inside the comparison. `>=` is not a valid order for `sort`: for equal items it
   says "a before b" and "b before a", and sort walks off the array. Fix: `>`. With g++ and `-D_GLIBCXX_DEBUG`
   the message is clearer: `Error: comparison doesn't meet irreflexive requirements, assert(!(a < a)).`
   With plain g++ -O2 on this input it printed the names and exited normally, so the bug can hide.
