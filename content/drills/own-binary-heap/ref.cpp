#include <bits/stdc++.h>
using namespace std;
int main() {
    int m; scanf("%d", &m);
    vector<int> h(1);                 // 1-based: h[0] unused, children of i are 2i and 2i+1
    while (m--) {
        char s[8]; scanf("%s", s);
        if (s[1] == 'u') {            // push
            int x; scanf("%d", &x);
            h.push_back(x);
            int i = (int)h.size() - 1;
            while (i > 1 && h[i / 2] > h[i]) { swap(h[i / 2], h[i]); i /= 2; }   // sift up
        } else {                      // pop
            int sz = (int)h.size() - 1;
            if (sz == 0) { puts("empty"); continue; }
            printf("%d\n", h[1]);
            h[1] = h[sz]; h.pop_back(); sz--;   // works when sz was 1 too
            int i = 1;
            while (2 * i <= sz) {                // sift down
                int c = 2 * i;
                if (c + 1 <= sz && h[c + 1] < h[c]) c++;   // smaller child, if there are two
                if (h[i] <= h[c]) break;
                swap(h[i], h[c]); i = c;
            }
        }
    }
}
