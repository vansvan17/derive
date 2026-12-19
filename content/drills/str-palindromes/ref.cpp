#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    cin >> s;
    int n = s.size();
    long long cnt = 0;
    int best = 0;
    auto grow = [&](int l, int r) {                    // two pointers walking outwards
        while (l >= 0 && r < n && s[l] == s[r]) {      // check both bounds first
            cnt++;                                     // every step is one more palindrome
            best = max(best, r - l + 1);
            l--, r++;
        }
    };
    for (int c = 0; c < n; c++) {
        grow(c, c);        // odd length: the centre is the letter c
        grow(c, c + 1);    // even length: the centre sits between c and c+1
    }
    cout << cnt << " " << best << "\n";
    return 0;
}
