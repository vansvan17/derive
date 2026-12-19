#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    // min-heap: the third template argument greater<> makes the SMALLEST pair the top
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
    for (int i = 1; i <= n; i++) {
        long long a;
        cin >> a;
        pq.push({a, i});                   // (size, id): equal sizes are ordered by id
    }
    long long total = 0;
    int nextId = n + 1;
    while (pq.size() > 1) {
        auto x = pq.top(); pq.pop();       // copy, not a reference: pop() would kill it
        auto y = pq.top(); pq.pop();
        cout << x.second << " " << y.second << "\n";
        total += x.first + y.first;        // long long: sizes add up
        pq.push({x.first + y.first, nextId++});
    }
    cout << total << "\n";
    return 0;
}
