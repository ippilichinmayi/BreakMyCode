// Bug: int is too small, the count can reach about 2 * 10^10.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    long long k;
    cin >> n >> k;
    unordered_map<long long, int> seen;
    seen[0] = 1;
    long long sum = 0;
    int count = 0;
    while (n--) {
        long long x;
        cin >> x;
        sum += x;
        if (seen.count(sum - k)) count += seen[sum - k];
        seen[sum]++;
    }
    cout << count << endl;
}
