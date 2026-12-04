```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    ptr = 0
    n = data[ptr]; ptr += 1
    f = [0] * (n + 1)
    for i in range(1, n+1):
        f[i] = data[ptr]; ptr += 1
    adj = [[] for _ in range(n+1)]
    for _ in range(n-1):
        u = data[ptr]; v = data[ptr+1]; ptr += 2
        adj[u].append(v)
        adj[v].append(u)

    dp_in = [0] * (n+1)
    dp_out = [0] * (n+1)

    # iterative post-order traversal
    stack = [(1, 0, 0)]  # (node, parent, visited_flag)
    while stack:
        node, parent, vis = stack.pop()
        if vis == 0:
            stack.append((node, parent, 1))
            for nei in adj[node]:
                if nei == parent:
                    continue
                stack.append((nei, node, 0))
        else:
            incl = f[node]
            excl = 0
            for nei in adj[node]:
                if nei == parent:
                    continue
                incl += dp_out[nei]
                excl += dp_in[nei] if dp_in[nei] > dp_out[nei] else dp_out[nei]
            dp_in[node] = incl
            dp_out[node] = excl

    ans = dp_in[1] if dp_in[1] > dp_out[1] else dp_out[1]
    print(ans)

if __name__ == "__main__":
    main()
```