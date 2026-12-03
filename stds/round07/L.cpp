#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n,ans=0;
int main(){
    cin >> n;
    for (ll x=1;x*x<=n;x++){
        ans+=n/(x*(x+1))*x;
        ans+=max(0ll,n%(x*(x+1))-x*x+1);
    }
    cout << ans << endl;
}
