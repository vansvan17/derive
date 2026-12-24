#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> par(n + 1, 0);
    vector<vector<int>> kids(n + 1);
    for (int v = 2; v <= n; v++) {
        cin >> par[v];
        kids[par[v]].push_back(v);             // children lists: parent may be larger than v
    }
    vector<int> sz(n + 1, 1), dep(n + 1, 0), nxt(n + 1, 0);   // nxt[v] = index of the next child of v to visit
    vector<int> st;                            // the explicit stack of vertices on the current path
    st.push_back(1);
    while (!st.empty()) {
        int v = st.back();
        if (nxt[v] < (int)kids[v].size()) {
            int c = kids[v][nxt[v]++];         // go down into the next unvisited child
            dep[c] = dep[v] + 1;
            st.push_back(c);
        } else {                               // all children done: v is finished
            st.pop_back();
            if (!st.empty()) sz[st.back()] += sz[v];   // add v's size to its parent
        }
    }
    string out;
    for (int v = 1; v <= n; v++) { out += to_string(sz[v]); out += v < n ? ' ' : '\n'; }
    for (int v = 1; v <= n; v++) { out += to_string(dep[v]); out += v < n ? ' ' : '\n'; }
    fputs(out.c_str(), stdout);
    return 0;
}
