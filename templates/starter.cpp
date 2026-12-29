// ---------- C++ STARTER (team's own; type this first) ----------
#include<bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>

using namespace std;
using namespace __gnu_pbds;
#define IOS ios::sync_with_stdio(false); cin.tie(nullptr);
#define int long long
#define double  long double

#define endl '\n'
#define ff first
#define ss second
#define pb push_back
#define all(x) (x).begin(), (x).end()
#define rall(x) (x).rbegin(), (x).rend()
#define in(v) for(auto &i:(v)) cin>>i
#define pr(v) for(auto &i:(v)) cout<<i<<" "
#define yes {cout << "Yes" << endl; return;}
#define no {cout << "No" << endl; return;}

using pii = pair<int,int>;
using vi = vector<int>;
using vvi = vector<vi>;
using vii = vector<pii>;
using vvii = vector<vii>;
using vc = vector<char>;
using vvc = vector<vc>;
using vb = vector<bool>;
using vvb = vector<vb>;
using ti = tuple<int,int,int>;
using mii = map<int,int>;
using mci = map<char,int>;

const int INF = (int)1e18;
const int MOD = 1e9 + 7;

// first x in [lo, hi] with f(x) true (false..false true..true); hi + 1 if none
template<class F>
int ft(int lo, int hi, F f) {
    hi++;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (f(mid)) hi = mid;
        else lo = mid + 1;
    }
    return hi;
}

// last x in [lo, hi] with f(x) true (true..true false..false); lo - 1 if none
template<class F>
int lt(int lo, int hi, F f) {
    lo--;
    while (lo < hi) {
        int mid = lo + (hi - lo + 1) / 2;
        if (f(mid)) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}

const bool TESTCASES = true;
// interactive hai toh #def endl hata

void solve()
{

}


signed main()
{
    IOS; int t = 1;

    //freopen("input.in", "r", stdin);
    //freopen("output.out", "w", stdout);

    if(TESTCASES) cin >> t;
    while(t--) solve();
}
