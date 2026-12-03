#include <bits/stdc++.h>
using i64 = long long;
using i128 = __int128;

void solve() {
    int n, x;
    std::cin >> n >> x;
    std::vector<i64> a(n), l(n), c(n);
    i128 sl = 0, sa = 0;
    i64 sc = 0;
    for (int i = 0; i < n; ++i) {
        std::cin >> a[i];
        l[i] = (a[i] + 1) / x;
        c[i] = std::max(0LL, a[i] - l[i] * x);
        sl += l[i];
        sc += c[i];
        sa += a[i];
        c[i] = x - c[i] - 1;
    }
    i128 ans = sa - (x - 1) * sl, pool = ans - sc;
    std::sort(c.begin(), c.end());
    for (auto cc: c) {
        if (pool < cc) {
            break;
        }
        pool -= cc;
        ans -= x - 1;
    }
    if (x > 1) {
        ans -= pool / (x - 1) * (x - 1);
    }
    int output = ans % 998244353;
    std::cout << output << '\n';
}

int main() {
    std::cin.tie(nullptr)->sync_with_stdio(false);
    int T = 1;
    std::cin >> T;
    while (T--) solve();
    return 0;
}
