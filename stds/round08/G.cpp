#include <bits/stdc++.h>
using i64 = long long;

void solve() {
    int a, b, c;
    std::cin >> a >> b >> c;
    std::string x, y1, y2;
    x.push_back('3');
    for (int i = 0; i < a; ++i) {
        x.push_back('0');
    }
    for (int i = 0; i <= b; ++i) {
        y1.push_back('3');
        y2.push_back('3');
    }
    y2.back() = '4';
    std::cout << x << ' ' << y1 << ' ' << x << ' ' << y2 << '\n';
}

int main() {
    std::cin.tie(nullptr)->sync_with_stdio(false);
    int T = 1;
    // std::cin >> T;
    while (T--) solve();
    return 0;
}
