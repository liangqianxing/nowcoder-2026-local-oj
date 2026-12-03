#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;

    vector<int> row(n + 1), col(n + 1);
    int mostLit = 0;

    for (int i = 0; i < m; ++i) {
        int x, y;
        cin >> x >> y;
        mostLit = max(mostLit, ++row[x]);
        mostLit = max(mostLit, ++col[y]);
    }

    cout << n - mostLit << '\n';
    return 0;
}
