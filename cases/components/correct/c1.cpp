#include <bits/stdc++.h>
using namespace std;

vector<int> parent_of;

int find_root(int x) {
    while (parent_of[x] != x) x = parent_of[x] = parent_of[parent_of[x]];
    return x;
}

int main() {
    int n, m;
    cin >> n >> m;
    parent_of.resize(n + 1);
    iota(parent_of.begin(), parent_of.end(), 0);
    int count = n;
    while (m--) {
        int u, v;
        cin >> u >> v;
        u = find_root(u);
        v = find_root(v);
        if (u != v) {
            parent_of[u] = v;
            count--;
        }
    }
    cout << count << endl;
}
