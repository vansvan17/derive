#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        string s;
        cin >> s;
        vector<long long> num;                        // new stacks for every expression
        vector<char> op;
        auto prec = [](char c) { return c == '*' ? 2 : (c == '+' || c == '-') ? 1 : 0; };   // '(' is 0
        auto apply = [&]() {
            long long y = num.back(); num.pop_back();   // right operand is on top
            long long x = num.back(); num.pop_back();
            char o = op.back(); op.pop_back();
            num.push_back(o == '+' ? x + y : o == '-' ? x - y : x * y);
        };
        for (size_t i = 0; i < s.size();) {
            char c = s[i];
            if (isdigit(c)) {                         // whole number, several digits
                long long v = 0;
                while (i < s.size() && isdigit(s[i])) v = v * 10 + (s[i++] - '0');
                num.push_back(v);
                continue;                             // i already moved on
            }
            if (c == '(') {
                op.push_back(c);
            } else if (c == ')') {
                while (op.back() != '(') apply();
                op.pop_back();                        // throw the '(' away
            } else {
                while (!op.empty() && prec(op.back()) >= prec(c)) apply();   // >= : left to right
                op.push_back(c);
            }
            i++;
        }
        while (!op.empty()) apply();                  // signs left over
        cout << num.back() << "\n";
    }
    return 0;
}
