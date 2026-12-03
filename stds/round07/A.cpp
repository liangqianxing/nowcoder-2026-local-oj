#include<bits/stdc++.h>
using namespace std;
const int maxn=1e6+5;
int T,n,a[maxn];
void solve(){
    cin >> n;
    for (int i=1;i<=n;i++) cin >> a[i];
    int ans=0;
    for (int i=30;i>=0;i--){
        bool flag=1;
        int pre=0,mask=ans|((1<<i)-1);
        for (int j=1;j<=n;j++){
            int res=a[j]^(a[j]&mask);
            if ((res|mask)<pre) flag=0;
            for (int k=30;k>=0;k--) if ((mask>>k)&1){
                if ((res|(mask&((1<<k)-1)))<pre) res|=1<<k;
            }
            pre=res;
        }
        if (!flag) ans|=1<<i;
    }
    cout << ans << endl;
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> T;
    while (T--) solve();
}