#include <bits/stdc++.h>
using i64 = long long;

const int MOD = 998244353;

void solve() {
    int n, m;
    std::cin >> n >> m;

    int len = 2 * n - 1;
    std::vector<int> forced(len + 1);
    bool impossible = false;

    for (int i = 0; i < m; i++) {
        int x;
        std::cin >> x;
        if (x > len) {
            impossible = true;
        } else {
            forced[x] = 1;
        }
    }

    if (impossible) {
        std::cout << 0 << '\n';
        return;
    }

    std::vector<int> dp(len + 2), next(len + 2);
    dp[0] = 1;

    for (int pos = 0; pos < len; pos++) {
        std::fill(next.begin(), next.end(), 0);

        int max_height = std::min(pos, len - pos + 1);
        int max_next_height = len - pos;

        for (int h = pos & 1; h <= max_height; h += 2) {
            if (dp[h] == 0) continue;

            if (h + 1 <= max_next_height) {
                next[h + 1] += dp[h];
                if (next[h + 1] >= MOD) next[h + 1] -= MOD;
            }

            if (!forced[pos + 1] && h > 0) {
                next[h - 1] += dp[h];
                if (next[h - 1] >= MOD) next[h - 1] -= MOD;
            }
        }

        dp.swap(next);
    }

    std::cout << dp[1] << '\n';
}

int main() {
    std::cin.tie(nullptr)->sync_with_stdio(false);
    int T = 1;
    std::cin >> T;
    while (T--) solve();
    return 0;
}
