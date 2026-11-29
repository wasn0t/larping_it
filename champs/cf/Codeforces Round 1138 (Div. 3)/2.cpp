#include <iostream> 
#include <vector> 
#include <algorithm>
#include <string>
#include <cmath>
using namespace std;
 
long long nod(long long a, long long b) {
    while (b != 0) {
        long long rem = a % b;
        a = b;
        b = rem;
    }
    return a;
}
 
long long nok(long long a, long long b) {
    if (a == 0 || b == 0) return 0;
    return (a / nod(a, b)) * b;
}
 
long long solve() {
    long long n,k,p;
    cin >> n >> k >> p;
    vector<long long> a(n);
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    sort(a.begin(), a.end());
    long long sumk = 0;
    long long res = 0;
    for (long long i = 0; i < n; i++) {
        sumk += a[i];
        res += a[i];
        if ((i+1)%k == 0) {
            if (sumk > p) {
                sumk=0;
            } else {
                res += (p - sumk);
                sumk=0;
            }
        
        }
    }
    return res;
}
 
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
 
    int t;
    cin >> t;
    while (t) {
        cout << solve() << "\n";
        t--;
    }
    return 0;
}