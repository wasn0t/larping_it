#include <iostream>
#include <vector>
#include <queue>
#include <algorithm>

using namespace std;

void solve() {
    int n, a, b;
    cin >> n >> a >> b;
    
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; ++i) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    auto get_dist = [&](int start) {
        vector<int> d(n + 1, -1);
        queue<int> q;
        d[start] = 0;
        q.push(start);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            for (int v : adj[u]) {
                if (d[v] == -1) {
                    d[v] = d[u] + 1;
                    q.push(v);
                }
            }
        }
        return d;
    };

    vector<int> da = get_dist(a);
    vector<int> db = get_dist(b);
    int D = da[b];

    vector<int> path;
    int curr = b;
    path.push_back(curr);
    while (curr != a) {
        for (int v : adj[curr]) {
            if (da[v] == da[curr] - 1) {
                curr = v;
                path.push_back(curr);
                break;
            }
        }
    }
    reverse(path.begin(), path.end());

    vector<int> in_path(n + 1, 0);
    for (int x : path) in_path[x] = 1;

    vector<int> max_branch(D + 1, 0);
    for (int i = 0; i <= D; ++i) {
        int root = path[i];
        queue<pair<int, int>> q;
        q.push({root, 0});
        vector<int> vis_local;
        in_path[root] = 2;
        vis_local.push_back(root);
        
        while (!q.empty()) {
            auto [u, dist] = q.front();
            q.pop();
            max_branch[i] = max(max_branch[i], dist);
            for (int v : adj[u]) {
                if (!in_path[v]) {
                    in_path[v] = 2;
                    vis_local.push_back(v);
                    q.push({v, dist + 1});
                }
            }
        }
        for (int x : vis_local) {
            if (x != root) in_path[x] = 0;
        }
        in_path[root] = 1;
    }

    int ans = 1e9;
    for (int i = 0; i <= D; ++i) {
        int dist_a = i;
        int dist_b = D - i;
        int diff = abs(dist_a - dist_b);
        int base = max(dist_a, dist_b);
        
        if (diff == 0) {
            if (max_branch[i] > 0 || (i == 0 && adj[a].size() <= 1) || (i == D && adj[b].size() <= 1)) {
                ans = min(ans, base);
            }
        } else {
            int rem_even = diff % 2;
            int need = (diff + 1) / 2;
            if (max_branch[i] >= need) {
                ans = min(ans, base + rem_even);
            }
            if (max_branch[i] > 0) {
                int extra_steps = 0;
                if (max_branch[i] < need) {
                    int reach = max_branch[i];
                    int rem_diff = diff - 2 * reach;
                    extra_steps = (rem_diff + 1) / 2 * 2;
                    if (rem_diff % 2 == 1) extra_steps--;
                }
                ans = min(ans, base + rem_even + extra_steps);
            }
        }
    }

    for (int i = 1; i <= n; ++i) {
        if (adj[i].size() <= 1) {
            ans = min(ans, max(da[i], db[i]));
        }
    }

    cout << ans << "\n";
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int t;
    cin >> t;
    while (t--) {
        solve();
    }
    
    return 0;
}
