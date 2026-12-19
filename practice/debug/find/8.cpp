// Sort people by score, highest first; equal scores keep any order. Print the names.
// Try:  the input below has 40 people who all have the same score
//   python3 -c "print(40); [print('p%d' % i, 7) for i in range(40)]" | ./a
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<string, int>> p(n);
    for (auto &[name, score] : p) cin >> name >> score;
    sort(p.begin(), p.end(), [](const pair<string, int> &a, const pair<string, int> &b) { return a.second >= b.second; });
    for (auto &[name, score] : p) cout << name << " ";
    cout << "\n";
}
