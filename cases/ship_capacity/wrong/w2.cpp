// Bug: does not count the last, partly filled day.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, d;
    cin >> n >> d;
    vector<int> w(n);
    for (int &x : w) cin >> x;
    int lo = *max_element(w.begin(), w.end());
    int hi = accumulate(w.begin(), w.end(), 0);
    while (lo < hi) {
        int mid = (lo + hi) / 2, days = 0, load = 0;
        for (int x : w) {
            if (load + x > mid) {
                days++;
                load = 0;
            }
            load += x;
        }
        if (days <= d) hi = mid;
        else lo = mid + 1;
    }
    cout << lo << endl;
}
