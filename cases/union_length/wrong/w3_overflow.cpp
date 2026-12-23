// Bug: int is too small, the covered length can reach 4 * 10^9.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<int, int>> a(n);
    for (auto &p : a) cin >> p.first >> p.second;
    sort(a.begin(), a.end());
    int total = 0, end = a[0].first;
    for (auto &p : a) {
        int from = max(p.first, end);
        if (p.second > from) total += p.second - from;
        end = max(end, p.second);
    }
    cout << total << endl;
}
