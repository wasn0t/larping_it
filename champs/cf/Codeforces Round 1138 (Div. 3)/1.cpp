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

int solve() {
    int l,a,b;
    cin >> l >> a >> b;;
    int num_a = nok(l,a) / a;
    int num_b = nok(l,b) / b;
    vector<int> aa;
    vector<int> bb;
    int res = 0;
    for (int ia = 0; ia < num_a*a; ia+=a) {
        aa.push_back(ia % l);
        //cout << ia % l << " ";
    }
    //cout << ";;";
    for (int ib = 0; ib < num_b*b; ib+=b) {
        //cout << ib % l << " ";
        if (std::find(aa.begin(), aa.end(), ib%l) != aa.end()) {
            res += 1;
        }
    }
    //cout << ";;";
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