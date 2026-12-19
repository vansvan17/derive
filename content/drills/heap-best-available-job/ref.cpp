#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> r(n), d(n);
    for (int i = 0; i < n; i++) cin >> r[i] >> d[i];
    vector<int> ord(n);
    iota(ord.begin(), ord.end(), 0);
    sort(ord.begin(), ord.end(), [&](int x, int y) { return r[x] < r[y]; });   // by arrival
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;   // (d, index)
    long long now = 0, wait = 0;           // times reach 1e11: long long
    vector<int> order;
    int p = 0;
    while (p < n || !pq.empty()) {
        if (pq.empty() && now < r[ord[p]]) now = r[ord[p]];     // nobody waits: jump to next arrival
        while (p < n && r[ord[p]] <= now) {                    // <=: arriving exactly now counts as waiting
            pq.push({d[ord[p]], ord[p]});
            p++;
        }
        auto cur = pq.top(); pq.pop();     // shortest haircut; ties go to the smaller index
        wait += now - r[cur.second];
        now += cur.first;
        order.push_back(cur.second + 1);
    }
    cout << wait << "\n";
    for (int i = 0; i < n; i++) cout << order[i] << (i + 1 < n ? " " : "\n");
    return 0;
}
