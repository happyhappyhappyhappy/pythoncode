#include<bits/stdc++.h>
using namespace std;

int main(){
    int N,Q;
    cin >> N >> Q;
    vector<int> P(N);
    vector<int> R(N);
    for(int j=0;j<N;j++){
        cin >> P[j];
        P[j]=P[j]-1;
        R[P[j]]=j;
    }
    for(int q=0;q<Q;q++){
        int a;
        cin >> a;
        a=a-1;
        P[R[a]]=-1;
        R[a]=R.size();
        P.push_back(a);
    }
    for(auto a:P){
        if(a!=-1){
            cout << a+1 << " ";
        }
    }
    cout << endl;
}