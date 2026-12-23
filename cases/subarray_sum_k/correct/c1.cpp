#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    long long k;
    cin >> n >> k;
    unordered_map<long long, long long> seen;
    seen[0] = 1;
    long long sum = 0, count = 0;
    while (n--) {
        long long x;
        cin >> x;
        sum += x;
        if (seen.count(sum - k)) count += seen[sum - k];
        seen[sum]++;
    }
    cout << count << endl;
}
