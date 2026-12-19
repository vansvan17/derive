#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    string line;
    getline(cin, line);                            // the rest of the first line
    unordered_map<string, ll> bal;
    vector<vector<pair<string, ll>>> done;         // the changes of every order in force
    auto apply = [&](vector<pair<string, ll>> ch) {
        for (auto &[name, d] : ch) bal[name] += d;
        done.push_back(move(ch));
    };
    while (n--) {
        getline(cin, line);
        stringstream ss(line);
        string op, name;
        ll x;
        ss >> op;
        if (op == "DEPOSIT") {
            ss >> name >> x;
            apply({{name, x}});
        } else if (op == "SEND") {
            ss >> name >> x;
            vector<pair<string, ll>> ch;
            string to;
            while (ss >> to) ch.push_back({to, x});
            ll need = x * (ll)ch.size();
            if (bal[name] < need) {
                cout << "REFUSED\n";
                continue;
            }
            ch.push_back({name, -need});
            apply(move(ch));
        } else if (op == "UNDO") {
            if (done.empty()) {
                cout << "NOTHING\n";
                continue;
            }
            for (auto &[who, d] : done.back()) bal[who] -= d;
            done.pop_back();
        } else {
            ss >> name;
            cout << bal[name] << "\n";
        }
    }
}
