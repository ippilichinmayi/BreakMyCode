// Bug: stores answers by value, so equal elements share one answer.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n), st;
    for (int &x : a) cin >> x;
    map<int, int> ans;
    for (int x : a) {
        while (!st.empty() && st.back() < x) {
            ans[st.back()] = x;
            st.pop_back();
        }
        st.push_back(x);
    }
    for (int x : a) cout << (ans.count(x) ? ans[x] : -1) << " ";
    cout << endl;
}
