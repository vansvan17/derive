#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n;
        string s;
        cin >> n >> s;
        map<int, int> cnt, first;              // fresh for every test case
        int bal = 0;
        cnt[0] = 1;                            // the empty prefix has balance 0, seen at position 0
        first[0] = 0;
        long long pairs = 0;                   // up to about n^2 / 4: long long
        int longest = 0;
        for (int i = 1; i <= n; i++) {
            bal += (s[i - 1] == '1') ? 1 : -1;
            if (cnt.count(bal)) {
                pairs += cnt[bal];                         // every earlier prefix with this balance
                longest = max(longest, i - first[bal]);    // the earliest one gives the longest stretch
            } else {
                first[bal] = i;                            // only the first time, never overwrite
            }
            cnt[bal]++;
        }
        cout << pairs << " " << longest << "\n";
    }
    return 0;
}
