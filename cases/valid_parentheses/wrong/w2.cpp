// Bug: scans left to right only, so extra '(' hide valid parts.
#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    cin >> s;
    int open = 0, close = 0, best = 0;
    for (char ch : s) {
        if (ch == '(') open++;
        else close++;
        if (open == close) best = max(best, 2 * close);
        if (close > open) open = close = 0;
    }
    cout << best << endl;
}
