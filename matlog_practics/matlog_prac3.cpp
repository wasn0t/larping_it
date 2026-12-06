#include <iostream>
using ll = long long;
using namespace std;

int main() {
    //1
    ll a,b;
    cin >> a >> b;
    cout << "Сумма: " << a+b << ", разность: " << a-b << ", произведение" << a*b << ", ср.арифм.: " << (a+b)/2.0 << "\n";

    //2
    double x;
    cin >> x;
    if (x > 0) { cout << x << "\n"; } 
    else { cout << -x << "\n"; }

    //3
    ll n;
    cin >> n;
    for (ll i = 1; i <= n; i++) {
        for (ll j = i; j <= n; j++) {
            cout << i << " " << j << "\n";
        }
    }
    
    //4
    //количество пар равно n*(n+1)/2
    //O(n) = n*(n+1)/2 для данного алгоритма

}
