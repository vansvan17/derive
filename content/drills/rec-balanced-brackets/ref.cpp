#include <bits/stdc++.h>
using namespace std;

int n;
string cur, out;

// open and close count the brackets used so far; cur is the text built so far
void rec(int open, int close) {
    if (close == n) {                          // n closes means n opens too: complete
        out += cur;
        out += '\n';
        return;
    }
    if (open < n) {                            // '(' first: it is the smaller character
        cur.push_back('(');
        rec(open + 1, close);
        cur.pop_back();
    }
    if (close < open) {                        // ')' only if some open bracket is still waiting
        cur.push_back(')');
        rec(open, close + 1);
        cur.pop_back();
    }
}

int main() {
    cin >> n;
    rec(0, 0);
    fputs(out.c_str(), stdout);
    return 0;
}
