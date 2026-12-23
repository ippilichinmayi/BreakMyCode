// Bug: a sliding window only works when every number is positive.
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    long long k;
    cin >> n >> k;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    long long sum = 0, count = 0;
    int left = 0;
    for (int i = 0; i < n; i++) {
        sum += a[i];
        while (left < i && sum > k) sum -= a[left++];
        if (sum == k) count++;
    }
    cout << count << endl;
}
