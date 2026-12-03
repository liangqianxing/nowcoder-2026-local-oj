#include <bits/stdc++.h>
using namespace std;

struct Point {
    long long x;
    long long y;
};

long long cross(Point a, Point b) {
    return a.x * b.y - a.y * b.x;
}

bool inside(Point a, Point b, Point p) {
    return cross(a, p) >= 0 && cross(p, b) >= 0;
}

int main() {
    int T;
    cin >> T;
    cout << fixed << setprecision(15);

    while (T--) {
        Point s, a, b;
        cin >> s.x >> s.y >> a.x >> a.y >> b.x >> b.y;
        if (cross(a, b) < 0)
            swap(a, b);

        double first = abs((double)cross(s, a)) / s.y;
        double second = abs((double)cross(s, b)) / s.y;
        double mn = min(first, second);
        double mx = max(first, second);

        if (inside(a, b, s))
            mn = 0;

        if (s.x != 0) {
            Point perpendicular;
            if (s.x > 0)
                perpendicular = {-s.y, s.x};
            else
                perpendicular = {s.y, -s.x};

            if (inside(a, b, perpendicular)) {
                double rodLength = hypot((double)a.x, (double)a.y);
                double sunLength = hypot((double)s.x, (double)s.y);
                mx = rodLength * sunLength / s.y;
            }
        }

        cout << mn << ' ' << mx << '\n';
    }
}
