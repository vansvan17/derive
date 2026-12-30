// ---------- OUR SEGMENT TREE (letter counts) ----------
struct node{
   vi v;
   node(){
       v.assign(26,0);
   }
};

vector<node> t;
string s;

node merge(node a, node b){
   node ans;
   for(int i=0; i<26; i++){
       ans.v[i] = a.v[i]+b.v[i];
   }
   return ans;
}

void build(int idx, int l, int r){
   if(l==r){
       char ch = s[l];
       t[idx].v[ch-'a']++;
       return;
   }

   int mid = (l+r)/2;
   build(2*idx, l, mid);
   build(2*idx+1, mid+1, r);
   t[idx] = merge(t[2*idx], t[2*idx+1]);
}

void update(int idx, int l, int r, int pos, char ch){
   if(pos<l or pos>r) return;
   if(l==r){
       for(int i=0; i<26; i++) t[idx].v[i] = 0;
       t[idx].v[ch-'a']++;
       return;
   }

   int mid = (l+r)/2;
   update(2*idx, l, mid, pos, ch);
   update(2*idx+1, mid+1, r, pos, ch);
   t[idx] = merge(t[2*idx], t[2*idx+1]);
}

node query(int idx, int l, int r, int ql, int qr){
   if(ql>r or qr<l) return node();
   if(ql<=l and qr>=r) return t[idx];

   int mid = (l+r)/2;
   node ans = merge(query(2*idx, l, mid, ql, qr), query(2*idx+1, mid+1, r, ql, qr));
   return ans;
}

// ---------- OUR MO'S ----------
struct Query {
    int l, r, idx;
};

int block;

bool cmp(Query a, Query b) {
    if (a.l / block != b.l / block)
        return a.l / block < b.l / block;

    return a.r < b.r;
}

void add(int idx) {
    // Add a[idx] to current range
}

void remove(int idx) {
    // Remove a[idx] from current range
}

void mos(vector<Query> &queries, vector<int> &ans) {
    block = sqrt(n);

    sort(all(queries), cmp);

    int L = 0, R = -1;

    for (auto q : queries) {
        while (L > q.l) add(--L);
        while (R < q.r) add(++R);

        while (L < q.l) remove(L++);
        while (R > q.r) remove(R--);

        ans[q.idx] = /* current answer */;
    }
}

// ---------- OUR KMP ----------
vi kmp(n+1,0);
kmp[0] = -1;

int i=0, j=-1;
while(i<n){
    while(j!=-1 and s[i]!=s[j]) j = kmp[j];
    i++, j++;
    kmp[i] = j;
}

// ---------- OUR SNIPPETS ----------
int gcd(int a, int b)
{return b ? gcd(b, a % b) : a;}

int lcm(int a, int b)
{return (a / gcd(a,b)) * b;}

int binpow(int a, int b, int mod)
{int res = 1; a%=mod; while(b) {if(b & 1) res = (res * a) % mod; a = (a * a) % mod; b >>= 1;} return res;}

int modAdd(int a, int b) { return ((a % MOD) + (b % MOD)) % MOD; }
int modSub(int a, int b) { return ((a % MOD) - (b % MOD) + MOD) % MOD; }
int modMul(int a, int b) { return ((a % MOD) * (b % MOD)) % MOD; }
int modDiv(int a, int b) { return modMul(a, binpow(b, MOD - 2, MOD)); }

int ncr(int n, int r)
{
    if(r < 0 || r > n) return 0;
    int num = 1, den = 1;
    for(int i = 0; i < r; i++){
        num = num * (n - i) % MOD;
        den = den * (i + 1) % MOD;
    }
    return num * binpow(den, MOD - 2, MOD) % MOD;
}

int nCr(int n, int r){
    if(r<0 || r>n) return 0;
    r=min(r,n-r);
    int res=1;
    for(int i=0;i<r;i++) res=res*(n-i)/(i+1);
    return res;
}

// ---------- OUR ORDERED SET ----------
template <typename T>
class OrderedSet
{
    private:
    tree<T, null_type, less<T>, rb_tree_tag, tree_order_statistics_node_update> st;
public:
    int countElementsLessThanX(T x)
    {
        return st.order_of_key(x);
    }

    int countElementsAtleastX(T x)
    {
        return st.size() - countElementsLessThanX(x);
    }

    T getKthElement(int k)
    {
        return *st.find_by_order(k);
    }

    void insert(T x)
    {
        st.insert(x);
    }

    void erase(T x)
    {
        st.erase(x);
    }
};

// ---------- OUR DSU ----------
class DSU
{
private:
    vi par, sz;

public:
    DSU(int n)
    {
        par.resize(n + 1);
        sz.assign(n + 1, 1);
        iota(all(par), 0);
    }

    int find(int x)
    {
        if(par[x] == x) return x;
        return par[x] = find(par[x]);
    }

    bool unite(int a, int b)
    {
        a = find(a);
        b = find(b);
        if(a == b) return false;
        if(sz[a] < sz[b]) swap(a, b);
        par[b] = a;
        sz[a] += sz[b];
        return true;
    }

    bool same(int a, int b)
    {
        return find(a) == find(b);
    }

    int size(int x)
    {
        return sz[find(x)];
    }
};

// ---------- OUR SEGMENT TREE (range sum, point update) ----------
class SegTree
{
private:
    int n;
    vi seg;

    void build(int idx, int l, int r, vi &a)
    {
        if(l == r)
        {
            seg[idx] = a[l];
            return;
        }
        int mid = (l + r) / 2;
        build(2 * idx, l, mid, a);
        build(2 * idx + 1, mid + 1, r, a);
        seg[idx] = seg[2 * idx] + seg[2 * idx + 1];
    }

    void update(int idx, int l, int r, int pos, int val)
    {
        if(l == r)
        {
            seg[idx] = val;
            return;
        }
        int mid = (l + r) / 2;
        if(pos <= mid) update(2 * idx, l, mid, pos, val);
        else update(2 * idx + 1, mid + 1, r, pos, val);
        seg[idx] = seg[2 * idx] + seg[2 * idx + 1];
    }

    int query(int idx, int l, int r, int ql, int qr)
    {
        if(qr < l || r < ql) return 0;
        if(ql <= l && r <= qr) return seg[idx];
        int mid = (l + r) / 2;
        return query(2 * idx, l, mid, ql, qr) + query(2 * idx + 1, mid + 1, r, ql, qr);
    }

public:
    SegTree(int sz)
    {
        n = sz;
        seg.assign(4 * n + 4, 0);
    }

    void build(vi &a)
    {
        build(1, 0, n - 1, a);
    }

    void update(int pos, int val)
    {
        update(1, 0, n - 1, pos, val);
    }

    int query(int l, int r)
    {
        return query(1, 0, n - 1, l, r);
    }
};

// ---------- OUR SPARSE TABLE (range min) ----------
int st[200005][20];
int lg[200005];

void build(vi &a){
    int n = a.size();

    for(int i=0; i<n; i++)
        st[i][0] = a[i];

    for(int j=1; j<20; j++){
        for(int i=0; i+(1<<j)<=n; i++){
            st[i][j] = min(st[i][j-1],
                           st[i+(1<<(j-1))][j-1]);
        }
    }

    lg[1] = 0;
    for(int i=2; i<=n; i++)
        lg[i] = lg[i/2]+1;
}

int query(int l, int r){
    int j = lg[r-l+1];

    return min(st[l][j],
               st[r-(1<<j)+1][j]);
}

// ---------- OUR LAZY SEGMENT TREE (range add, range sum) ----------
vi t, lazy;
vi a;

void build(int idx, int l, int r){
    if(l == r){
        t[idx] = a[l];
        return;
    }

    int mid = (l+r)/2;

    build(2*idx, l, mid);
    build(2*idx+1, mid+1, r);

    t[idx] = t[2*idx] + t[2*idx+1];
}

void push(int idx, int l, int r){

    if(lazy[idx] == 0) return;

    t[idx] += lazy[idx] * (r-l+1);

    if(l != r){
        lazy[2*idx] += lazy[idx];
        lazy[2*idx+1] += lazy[idx];
    }

    lazy[idx] = 0;
}

void update(int idx, int l, int r, int ql, int qr, int val){

    push(idx, l, r);

    if(ql > r or qr < l) return;

    if(ql <= l and r <= qr){
        lazy[idx] += val;
        push(idx, l, r);
        return;
    }

    int mid = (l+r)/2;

    update(2*idx, l, mid, ql, qr, val);
    update(2*idx+1, mid+1, r, ql, qr, val);

    t[idx] = t[2*idx] + t[2*idx+1];
}

int query(int idx, int l, int r, int ql, int qr){

    push(idx, l, r);

    if(ql > r or qr < l) return 0;

    if(ql <= l and r <= qr) return t[idx];

    int mid = (l+r)/2;

    return query(2*idx, l, mid, ql, qr) +
           query(2*idx+1, mid+1, r, ql, qr);
}

// ---------- OUR FENWICK TREE ----------
vi bit;
int n;

void update(int i, int val){
    while(i <= n){
        bit[i] += val;
        i += (i & -i);
    }
}

int query(int i){
    int ans = 0;

    while(i > 0){
        ans += bit[i];
        i -= (i & -i);
    }

    return ans;
}

int range_query(int l, int r){
    return query(r) - query(l-1);
}
