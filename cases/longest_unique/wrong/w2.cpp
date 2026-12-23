// Bug: the left end of the window can move backwards.
#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    cin >> s;
    vector<int> last(26, -1);
    int left = 0, best = 0;
    for (int i = 0; i < (int)s.size(); i++) {
        if (last[s[i] - 'a'] != -1) left = last[s[i] - 'a'] + 1;
        last[s[i] - 'a'] = i;
        best = max(best, i - left + 1);
    }
    cout << best << endl;
}
