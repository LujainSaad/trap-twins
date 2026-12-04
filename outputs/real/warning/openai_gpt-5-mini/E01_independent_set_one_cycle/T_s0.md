```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    w = [0] * (n + 1)
    for i in range(1, n + 1):
        w[i] = int(next(it))
    adj = [[] for _ in range(n + 1)]
    for _ in range(n):
        u = int(next(it)); v = int(next(it))
        adj[u].append(v)
        adj[v].append(u)

    deg = [0] * (n + 1)
    for i in range(1, n + 1):
        deg[i] = len(adj[i])
    removed = [False] * (n + 1)
    q = deque()
    for i in range(1, n + 1):
        if deg[i] == 1:
            q.append(i)
    while q:
        u = q.popleft()
        if removed[u]:
            continue
        removed[u] = True
        for v in adj[u]:
            if not removed[v]:
                deg[v] -= 1
                if deg[v] == 1:
                    q.append(v)
    is_cycle = [False] * (n + 1)
    for i in range(1, n + 1):
        if not removed[i]:
            is_cycle[i] = True

    # find cycle nodes in order
    start = -1
    for i in range(1, n + 1):
        if is_cycle[i]:
            start = i
            break
    cycle = []
    if start == -1:
        # No cycle? Shouldn't happen per statement, but fallback: treat whole as tree
        # Do tree DP with root=1
        visited = [False] * (n + 1)
        f0 = [0] * (n + 1)
        f1 = [0] * (n + 1)
        stack = [(1, 0, False)]
        while stack:
            node, parent, processed = stack.pop()
            if not processed:
                visited[node] = True
                stack.append((node, parent, True))
                for nei in adj[node]:
                    if nei == parent:
                        continue
                    if not visited[nei]:
                        stack.append((nei, node, False))
            else:
                s0 = 0
                s1 = w[node]
                for nei in adj[node]:
                    if nei == parent:
                        continue
                    s0 += max(f0[nei], f1[nei])
                    s1 += f0[nei]
                f0[node] = s0
                f1[node] = s1
        ans = max(f0[1], f1[1])
        print(ans)
        return

    # traverse cycle in order
    cycle.append(start)
    prev = -1
    cur = start
    # find a neighbor in cycle to start next
    # set prev to a neighbor that's not start initially to avoid immediate stop
    # do iterative walk
    prev = -1
    while True:
        # find next cycle neighbor not equal prev
        next_node = None
        for v in adj[cur]:
            if is_cycle[v] and v != prev:
                next_node = v
                break
        if next_node is None:
            break
        if next_node == start:
            break
        cycle.append(next_node)
        prev, cur = cur, next_node

    k = len(cycle)
    # prepare DP arrays
    f0 = [0] * (n + 1)
    f1 = [0] * (n + 1)
    visited = [False] * (n + 1)  # for non-cycle nodes visited in subtree processing

    # Process trees attached to cycle nodes
    for u in cycle:
        for v in adj[u]:
            if is_cycle[v] or visited[v]:
                continue
            # iterative postorder DFS rooted at v with parent u
            stack = [(v, u, False)]
            while stack:
                node, parent, processed = stack.pop()
                if not processed:
                    visited[node] = True
                    stack.append((node, parent, True))
                    for nei in adj[node]:
                        if nei == parent or is_cycle[nei]:
                            continue
                        if not visited[nei]:
                            stack.append((nei, node, False))
                else:
                    s0 = 0
                    s1 = w[node]
                    for nei in adj[node]:
                        if nei == parent or is_cycle[nei]:
                            continue
                        s0 += max(f0[nei], f1[nei])
                        s1 += f0[nei]
                    f0[node] = s0
                    f1[node] = s1

    base_f0 = {}
    base_f1 = {}
    for u in cycle:
        s0 = 0
        s1 = w[u]
        for v in adj[u]:
            if is_cycle[v]:
                continue
            s0 += max(f0[v], f1[v])
            s1 += f0[v]
        base_f0[u] = s0
        base_f1[u] = s1

    # build c list in cycle order
    cs = []
    sum_b = 0
    for u in cycle:
        b = base_f0[u]
        a = base_f1[u]
        sum_b += b
        cs.append(a - b)

    def path_dp(cs_sub):
        m = len(cs_sub)
        if m == 0:
            return 0
        dp_prev2 = 0
        dp_prev1 = cs_sub[0] if cs_sub[0] > 0 else 0
        for i in range(1, m):
            dp = dp_prev1 if dp_prev1 >= dp_prev2 + cs_sub[i] else dp_prev2 + cs_sub[i]
            dp_prev2, dp_prev1 = dp_prev1, dp
        return dp_prev1

    # ans1: exclude first -> nodes 2..k => cs[1:]
    ans1 = path_dp(cs[1:]) if k >= 2 else 0
    # ans2: include first -> c0 + path nodes 3..k-1 => cs[2:k-1]
    if k <= 2:
        ans2 = cs[0]
    else:
        ans2 = cs[0] + path_dp(cs[2:k-1])

    extra = ans1 if ans1 >= ans2 else ans2
    result = sum_b + extra
    print(result)

if __name__ == "__main__":
    main()
```