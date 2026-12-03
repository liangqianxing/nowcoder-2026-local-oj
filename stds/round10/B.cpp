#include <bits/stdc++.h>
using namespace std;

int main() {
    long long n, m, k;
    cin >> n >> m >> k;

    long double ans = (long double)m * k * (2.0L * n + k - 1)
                    / (2.0L * (n + k));
    cout << fixed << setprecision(10) << ans << "\n";
}
