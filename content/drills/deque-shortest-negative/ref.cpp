#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n;
        long long S;
        cin >> n >> S;
        vector<long long> P(n + 1, 0);                // P[j] = sum of the first j days
        for (int j = 1; j <= n; j++) {
            long long x;
            cin >> x;
            P[j] = P[j - 1] + x;
        }
        deque<int> dq;                                // candidate starts, P increasing front to back
        int best = n + 1;                             // n + 1 means "no run found"
        for (int j = 0; j <= n; j++) {                // j = 0 must enter the deque too
            while (!dq.empty() && P[j] - P[dq.front()] >= S) {   // every good start, not just one
                best = min(best, j - dq.front());
                dq.pop_front();                       // later ends are farther: never needed again
            }
            while (!dq.empty() && P[dq.back()] >= P[j]) dq.pop_back();   // j is nearer and not worse
            dq.push_back(j);
        }
        cout << (best == n + 1 ? -1 : best) << "\n";
    }
    return 0;
}
