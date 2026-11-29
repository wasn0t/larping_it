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
    long long n, c;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) {
        cin >> a[i];

        if (i == 2) {
            if (a[i]%2 == a[i-1]%2 && a[i-2]%2 != a[i]%2) {
                return 1;
            } else if (a[i]%2 == a[i-2]%2 && a[i-2]%2 != a[i-1]%2) {
                return 2;
            } else if (a[i]%2 != a[i-2]%2 && a[i-2]%2 == a[i-1]%2) {
                return 3;
            } else {
                c = a[i]%2;
                continue;
            }
        } else if (a[i] % 2 != c && i > 2) {
            return i+1;
        }
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    //cin >> t;
    t = 1;
    while (t) {
        cout << solve() << "\n";
        t--;
    }
    return 0;
}