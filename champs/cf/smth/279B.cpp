#include <iostream>
#include <vector>
#include <cmath>
#include <algorithm>

using namespace std;
using ll = long long;
const ll MOD = 1e9 + 7;
const int MAXN = 200005;
ll fact[MAXN], inv_fact[MAXN];

ll nod(ll a, ll b) {
    a = abs(a);
    b = abs(b);
    while (b != 0) {
        ll rem = a % b;
        a = b;
        b = rem;
    }
    return a;
}
ll nok(ll a, ll b) {
    if (a == 0 || b == 0) return 0;
    return (a / nod(a, b)) * b;
}
ll fast_pow(ll base, ll exp, ll mod = MOD) {
    ll res = 1;
    base = (base % mod + mod) % mod;
    while (exp > 0) {
        if (exp % 2 == 1) {
            res = (res * base) % mod;
        }
        base = (base * base) % mod;
        exp /= 2;
    }
    return res;
}
ll mod_inv(ll n, ll mod = MOD) {
    return fast_pow(n, mod - 2, mod);
}
void precompute_comb() {
    fact[0] = 1;
    for (int i = 1; i < MAXN; i++) {
        fact[i] = (fact[i - 1] * i) % MOD;
    }
    inv_fact[MAXN - 1] = mod_inv(fact[MAXN - 1]);
    for (int i = MAXN - 2; i >= 0; i--) {
        inv_fact[i] = (inv_fact[i + 1] * (i + 1)) % MOD;
    }
}
ll nCr(int n, int r) {
    if (r < 0 || r > n) return 0;
    return (((fact[n] * inv_fact[r]) % MOD) * inv_fact[n - r]) % MOD;
}
vector<ll> get_divisors(ll n) {
    vector<ll> ans;
    for (ll i = 1; i * i <= n; i++) {
        if (n % i == 0) {
            ans.push_back(i);
            if (i != n / i) {
                ans.push_back(n / i);
            }
        }
    }
    return ans;
}
vector<pair<ll, int>> factorize(ll n) {
    vector<pair<ll, int>> factors;
    for (ll i = 2; i * i <= n; i++) {
        if (n % i == 0) {
            int count = 0;
            while (n % i == 0) {
                n /= i;
                count++;
            }
            factors.push_back({i, count});
        }
    }
    if (n > 1) {
        factors.push_back({n, 1});
    }
    return factors;
}
bool is_prime(ll n) {
    if (n <= 1) return false;
    for (ll i = 2; i * i <= n; i++) {
        if (n % i == 0) return false;
    }
    return true;
}
vector<bool> sieve(int n) {
    vector<bool> prime(n + 1, true);
    if (n >= 0) prime[0] = false;
    if (n >= 1) prime[1] = false;
    
    for (int p = 2; p * p <= n; p++) {
        if (prime[p]) {
            for (int i = p * p; i <= n; i += p) {
                prime[i] = false;
            }
        }
    }
    return prime;
}


void solve() {
    ll n, t;
    cin >> n >> t;
    vector<ll> books(n);
    for (ll i = 0; i < n; i++) {
        cin >> books[i]; 
    }
    vector<ll> prefix(n);
    prefix[0] = books[0];
    for (ll i = 1; i < n; i++) {
        prefix[i] = prefix[i-1] + books[i];
    }
    ll i = 0,j = 0, res = 0, temp_t = 0;
    while (temp_t <= t) {
        temp_t += books[j];
        if (temp_t > t) {
            res = max(j-i, res);
            while (temp_t > t) {
                temp_t-=books[i];
                i++;
            }
        
        }
        if (j != n-1) {
            j++;
        } else {
            break;
        }
    }
    cout << res;


}
int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    ll t;
    //cin >> t;
    t = 1;
    while (t) {
        solve();
        t--;
    }
    return 0;
}