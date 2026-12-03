#include <bits/stdc++.h>
using namespace std;

double calc(int m, int r, int c, int k) {
    int cnt = k * m;
    int tim = max(c, k * m + (k - 1) * r);
    return 1.0 * cnt / tim;
}

int main() {
    int T;
    cin >> T;
    cout << fixed << setprecision(12);
    while (T--) {
        int m, r, c;
        cin >> m >> r >> c;
        int d = m + r;
        int k = (c + r + d - 1) / d;
        double ans = calc(m, r, c, k);
        if (k > 1) ans = max(ans, calc(m, r, c, k - 1));
        cout << ans << "\n";
    }
}
