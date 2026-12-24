#include <bits/stdc++.h>
using namespace std;

int n, k;
vector<int> chosen;
string out;

// chosen holds the numbers picked so far (increasing); the next one is at least start
void rec(int start) {
    int need = k - (int)chosen.size();         // how many numbers are still to pick
    if (need == 0) {
        for (int i = 0; i < k; i++) {
            if (i) out += ' ';
            out += to_string(chosen[i]);
        }
        out += '\n';
        return;
    }
    // v can be at most n - need + 1, or too few numbers remain above it
    for (int v = start; v <= n - need + 1; v++) {
        chosen.push_back(v);
        rec(v + 1);                            // the next number must be bigger than v
        chosen.pop_back();                     // undo before trying the next v
    }
}

int main() {
    cin >> n >> k;
    rec(1);
    fputs(out.c_str(), stdout);
    return 0;
}
