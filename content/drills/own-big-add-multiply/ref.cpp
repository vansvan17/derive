#include <bits/stdc++.h>
using namespace std;
vector<int> toVec(const string &s) {               // least significant digit first
    vector<int> v;
    for (int i = (int)s.size() - 1; i >= 0; i--) v.push_back(s[i] - '0');
    return v;
}
void trim(vector<int> &v) { while (v.size() > 1 && v.back() == 0) v.pop_back(); }  // keep one 0
string toStr(const vector<int> &v) {
    string s;
    for (int i = (int)v.size() - 1; i >= 0; i--) s += char('0' + v[i]);
    return s;
}
int main() {
    string sa, sb; cin >> sa >> sb;
    vector<int> a = toVec(sa), b = toVec(sb);
    // sum
    vector<int> s; int carry = 0;
    for (size_t i = 0; i < max(a.size(), b.size()); i++) {
        int d = carry + (i < a.size() ? a[i] : 0) + (i < b.size() ? b[i] : 0);
        s.push_back(d % 10); carry = d / 10;
    }
    if (carry) s.push_back(carry);                    // carry left after the loop
    trim(s);
    // product: add all partial products into cells first, carry once at the end
    vector<long long> c(a.size() + b.size(), 0);
    for (size_t i = 0; i < a.size(); i++)
        for (size_t j = 0; j < b.size(); j++) c[i + j] += a[i] * b[j];
    vector<int> p; long long cr = 0;
    for (size_t i = 0; i < c.size(); i++) {
        long long d = c[i] + cr;
        p.push_back(d % 10); cr = d / 10;
    }
    while (cr) { p.push_back(cr % 10); cr /= 10; }
    trim(p);                                           // 0 * x must print a single 0
    cout << toStr(s) << "\n" << toStr(p) << "\n";
}
