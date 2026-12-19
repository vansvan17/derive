// Count how often each lowercase letter appears, print the largest count.
// Try:  echo "Banana" | ./a
#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    cin >> s;
    int cnt[26] = {0};
    for (char c : s) cnt[c - 'a']++;
    cout << *max_element(cnt, cnt + 26) << "\n";
}
