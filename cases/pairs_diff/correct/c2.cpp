#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    map<int, int> seen;
    long long count = 0;
    while (n--) {
        int x;
        cin >> x;
        if (seen.count(x - k)) count += seen[x - k];
        if (k != 0 && seen.count(x + k)) count += seen[x + k];
        seen[x]++;
    }
    cout << count << endl;
}
