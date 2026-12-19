#include <bits/stdc++.h>
using namespace std;

// dbg(x, y) prints "x, y = ..." to the error stream, and only when you compile with -DLOCAL.
// On the judge LOCAL is not set, so the line vanishes: you cannot forget a debug print in a submission.
#ifdef LOCAL
template <class T> void dbgOne(const T &x) { cerr << x; }
template <class T> void dbgOne(const vector<T> &v) { cerr << "["; for (auto &x : v) { dbgOne(x); cerr << " "; } cerr << "]"; }
template <class A, class B> void dbgOne(const pair<A, B> &p) { cerr << "("; dbgOne(p.first); cerr << ", "; dbgOne(p.second); cerr << ")"; }
void dbgAll() { cerr << "\n"; }
template <class T, class... R> void dbgAll(const T &x, const R &...r) { dbgOne(x); if (sizeof...(r)) cerr << " | "; dbgAll(r...); }
#define dbg(...) (cerr << "line " << __LINE__ << ": " << #__VA_ARGS__ << " = ", dbgAll(__VA_ARGS__))
#else
#define dbg(...) void(0)
#endif

int main() {
    vector<int> a = {3, 1, 2};
    pair<int, int> p = {4, 5};
    int n = 3;
    dbg(n, a, p);
    cout << n << "\n";
}
