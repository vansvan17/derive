#include <bits/stdc++.h>
using namespace std;

string out;

// move the top k disks from peg 'from' to peg 'to', using the third peg as the spare
void rec(int k, int from, int to) {
    if (k == 0) return;
    int spare = 6 - from - to;                 // pegs are 1, 2, 3 and add up to 6
    rec(k - 1, from, spare);                   // the k-1 smaller disks get out of the way
    out += char('0' + from);                   // the biggest of the k disks moves
    out += ' ';
    out += char('0' + to);
    out += '\n';
    rec(k - 1, spare, to);                     // the k-1 smaller disks go back on top
}

int main() {
    int n;
    cin >> n;
    printf("%lld\n", (1LL << n) - 1);          // 2^n - 1 moves
    rec(n, 1, 3);
    fputs(out.c_str(), stdout);
    return 0;
}
