```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]

    BITS = 30  # since ai < 2^30

    # Trie represented as list of [child0, child1], -1 means absent
    trie = [[-1, -1]]
    def new_node():
        trie.append([-1, -1])
        return len(trie) - 1

    def insert(x):
        node = 0
        for k in range(BITS-1, -1, -1):
            b = (x >> k) & 1
            nxt = trie[node][b]
            if nxt == -1:
                nxt = new_node()
                trie[node][b] = nxt
            node = nxt

    def query_max_xor(x):
        node = 0
        res = 0
        for k in range(BITS-1, -1, -1):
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
    ans = 0
    for val in a:
        pref ^= val
        # max of pref xor any previous prefix
        cur = query_max_xor(pref)
        if cur > ans:
            ans = cur
        insert(pref)

    print(ans)

if __name__ == "__main__":
    main()
```