#include <bits/stdc++.h>
using namespace std;

int n, m, fullMask;
vector<vector<long long>> a;
vector<long long> dp;

long long solve(int mask) {
    if (mask == fullMask) {
        return 0;
    }

    long long& res = dp[mask];
    if (res != LLONG_MIN) {
        return res;
    }

    int remaining = fullMask ^ mask;
    int i = __builtin_ctz(remaining);
    int withoutI = remaining ^ (1 << i);

    res = -(1LL << 60);
    for (int x = withoutI; x; x &= x - 1) {
        int j = __builtin_ctz(x);
        int afterJ = withoutI & ~((1 << (j + 1)) - 1);
        for (int y = afterJ; y; y &= y - 1) {
            int k = __builtin_ctz(y);
            int nextMask = mask | (1 << i) | (1 << j) | (1 << k);
            long long score = a[i][j] + a[i][k] + a[j][k];
            res = max(res, score + solve(nextMask));
        }
    }

    return res;
}

int main() {
    cin >> n;
    m = 3 * n;
    a.assign(m, vector<long long>(m));
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < m; j++) {
            cin >> a[i][j];
        }
    }

    fullMask = (1 << m) - 1;
    dp.assign(1 << m, LLONG_MIN);
    cout << solve(0) << "\n";
}
