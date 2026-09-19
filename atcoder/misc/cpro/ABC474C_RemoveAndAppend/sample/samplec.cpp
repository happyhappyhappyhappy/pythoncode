#include <bits/stdc++.h>
using namespace std;

int main(){
    int N,Q;
    cin >> N >> Q;
    vector<int> P(N);
    vector<int> R(N);
    for(int i = 0; i < N; i++) {
        cin >> P[i];
        P[i]--;
        R[P[i]] = i;
    }
    for(int q = 0; q < Q; q++) {
        int a;
        cin >> a;
        a--;
        P[R[a]] = -1;
        R[a] = P.size();
        printf("%d\n",R[a]);
        P.push_back(a);
    }
    for(auto a: P) {
        if(a != -1) cout << a + 1 << " ";
    }
    cout << endl;
}