#include <bits/stdc++.h>
using namespace std;

int n;
vector<int> a, cur;
vector<bool> used;
long long cnt = 0;
string out;

// cur holds the values placed in positions 0..depth-1; a is sorted
void rec(int depth) {
    if (depth == n) {
        for (int i = 0; i < n; i++) {
            if (i) out += ' ';
            out += to_string(cur[i]);
        }
        out += '\n';
        cnt++;
        return;
    }
    for (int i = 0; i < n; i++) {
        if (used[i]) continue;
        // an equal value just before i that is still unused was a copy we could have
        // placed here already: placing i instead would repeat that arrangement
        if (i > 0 && a[i] == a[i - 1] && !used[i - 1]) continue;
        used[i] = true;
        cur.push_back(a[i]);
        rec(depth + 1);
        cur.pop_back();
        used[i] = false;                       // undo, or the next sibling sees a wrong state
    }
}

int main() {
    cin >> n;
    a.resize(n);
    for (auto &x : a) cin >> x;
    sort(a.begin(), a.end());
    used.assign(n, false);
    rec(0);
    fputs(out.c_str(), stdout);
    printf("%lld\n", cnt);
    return 0;
}
