```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]

    # Trie nodes: each node is [child0, child1], initialized to -1
    trie = [[-1, -1]]
    def insert(x):
        node = 0
        for k in range(29, -1, -1):
            b = (x >> k) & 1
            nxt = trie[node][b]
            if nxt == -1:
                nxt = len(trie)
                trie[node][b] = nxt
                trie.append([-1, -1])
            node = nxt

    def query_max_xor(x):
        node = 0
        res = 0
        for k in range(29, -1, -1):
            b = (x >> k) & 1
            want = 1 - b
            if trie[node][want] != -1:
                res |= (1 << k)
                node = trie[node][want]
            else:
                node = trie[node][b]
        return res

    pref = 0
    insert(0)
    best = 0
    for v in arr:
        pref ^= v
        cur = query_max_xor(pref)
        if cur > best:
            best = cur
        insert(pref)

    print(best)

if __name__ == "__main__":
    main()
```