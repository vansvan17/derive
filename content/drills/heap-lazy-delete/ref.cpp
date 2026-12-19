#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    vector<long long> cur(200001, -1);     // current value of each id, -1 = not on the board
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
    while (q--) {
        string op;
        cin >> op;
        if (op == "pop") {
            // throw away entries that no longer match the truth (changed or already popped)
            while (!pq.empty() && cur[pq.top().second] != pq.top().first) pq.pop();
            if (pq.empty()) {              // check AFTER the cleaning, not before
                cout << "empty\n";
            } else {
                cout << pq.top().second << " " << pq.top().first << "\n";
                cur[pq.top().second] = -1; // mark it gone, or a twin entry would come out again
                pq.pop();
            }
        } else {                           // add and set do the same: record, push a new entry
            int id;
            long long v;
            cin >> id >> v;
            cur[id] = v;
            pq.push({v, id});              // the old entry stays inside and goes stale
        }
    }
    return 0;
}
