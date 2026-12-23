// Bug: does not allow an activity to start when another ends.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<int, int>> a(n);
    for (auto &p : a) cin >> p.second >> p.first;
    sort(a.begin(), a.end());
    int last = -1, count = 0;
    for (auto &p : a) {
        if (p.second > last) {
            count++;
            last = p.first;
        }
    }
    cout << count << endl;
}
