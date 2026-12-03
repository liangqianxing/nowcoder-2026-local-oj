#include<bits/stdc++.h>
using namespace std;
int n,A,B;
void pt(int x,int y){
    cout << x << " " << x%y << " " << y << endl;
}
int main(){
    cin >> n;
    A=n+n/2,B=n*2+n/2;
    if (n%2==1){
        pt(n*3-1,A);
        for (int i=1;i<=n/2;i++) pt(A+i,A-i);
        for (int i=1;i<=n/2;i++) pt(B+i-1,B-i);
    } else {
        pt(B,A); pt (A+1,1);
        for (int i=1;i<n/2;i++) pt(B+i,B-i);
        for (int i=1;i<n/2;i++) pt(A+i+1,A-i);
    }
}