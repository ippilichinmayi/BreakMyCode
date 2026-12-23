#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<long long, long long>> a(n);
    for (auto &p : a) cin >> p.first >> p.second;
    sort(a.begin(), a.end());
    long long total = 0, end = LLONG_MIN;
    for (auto &p : a) {
        long long from = max(p.first, end);
        if (p.second > from) total += p.second - from;
        end = max(end, p.second);
    }
    cout << total << endl;
}
