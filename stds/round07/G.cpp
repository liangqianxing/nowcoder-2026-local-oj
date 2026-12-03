#include<bits/stdc++.h>
using namespace std;
int n;
set<int> S;
int main(){
    cin >> n;
    for (int i=0;i<n;i++){
        int x; cin >> x;
        S.insert(x);
    }
    if (S.size()<=3) cout << "YES" << endl; else cout << "NO" << endl;
}