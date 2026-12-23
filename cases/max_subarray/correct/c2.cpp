#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    long long best = LLONG_MIN, cur = 0;
    while (n--) {
        long long x;
        cin >> x;
        cur = max(cur, 0LL) + x;
        best = max(best, cur);
    }
    cout << best << endl;
}
