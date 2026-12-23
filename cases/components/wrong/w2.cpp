// Bug: joins the vertices themselves instead of their roots.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> p(n + 1);
    iota(p.begin(), p.end(), 0);
    while (m--) {
        int u, v;
        cin >> u >> v;
        if (u > v) swap(u, v);
        p[v] = u;
    }
    int count = 0;
    for (int i = 1; i <= n; i++) count += p[i] == i;
    cout << count << endl;
}
