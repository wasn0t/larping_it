#include <iostream>
#include <algorithm>

using namespace std;

// Расширенный алгоритм Евклида
long long gcd_ext(long long a, long long b, long long& x, long long& y) {
    if (b == 0) {
        x = 1;
        y = 0;
        return a;
    }
    long long x1, y1;
    long long g = gcd_ext(b, a % b, x1, y1);
    x = y1;
    y = x1 - y1 * (a / b);
    return g;
}

// Для уравнения y*b + z*c = R (где z <= y) находит решение b, c >= 0
// с минимальным b (что максимизирует b + c)
bool solve_yz(long long y, long long z, long long R, long long& b, long long& c) {
    if (R < 0) return false;
    long long xg, yg;
    long long g = gcd_ext(y, z, xg, yg);
    if (R % g != 0) return false;

    long long step_b = z / g;
    __int128 b0 = (__int128)xg * (R / g);
    long long rem = (long long)(b0 % step_b);
    if (rem < 0) rem += step_b;

    b = rem;
    __int128 c0 = (__int128)(R - (__int128)y * b) / z;
    if (c0 < 0) return false;

    c = (long long)c0;
    return true;
}

int main() {
    long long x1, y1, z1, d, x,y,z;
    // Вход: 0 < z <= y <= x, d >= 0
    if (!(cin >> d >> x1 >> y1 >> z1)) return 0;
    x = max(x1,max(y1,z1));
    z = min(x1, min(y1,z1));
    y = x1+y1+z1-x-z;
    long long best_sum = -1;
    long long best_a = 0, best_b = 0, best_c = 0;

    // Перебираем 'a' в пределах [0, z - 1]
    long long max_a = min(d / x, z - 1);
    for (long long a = 0; a <= max_a; ++a) {
        long long R = d - x * a;
        long long b, c;
        if (solve_yz(y, z, R, b, c)) {
            if (a + b + c > best_sum) {
                best_sum = a + b + c;
                best_a = a;
                best_b = b;
                best_c = c;
            }
        }
    }

    
    cout << best_sum << "\n";
    return 0;
}
