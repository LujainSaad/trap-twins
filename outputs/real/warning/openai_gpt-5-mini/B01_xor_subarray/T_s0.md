```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    BIT = 30  # since ai < 2^30, bits 29..0

    # Trie nodes: [left_index, right_index]
    trie = [[-1, -1]]

    def insert(x):
        node = 0
        for i in range(BIT-1, -1, -1):
            b = (x >> i) & 1
            nxt = trie[node][b]
            if nxt == -1:
                nxt = len(trie)
                trie[node][b] = nxt
                trie.append([-1, -1])
            node = nxt

    def query_max_xor(x):
        node = 0
        res = 0
        for i in range(BIT-1, -1, -1):
            b = (x >> i) & 1
            want = 1 - b
            if trie[node][want] != -1:
                res |= (1 << i)
                node = trie[node][want]
            else:
                node = trie[node][b]
        return res

    insert(0)
    pref = 0
    ans = 0
    for val in a:
        pref ^= val
        # maximize pref ^ some previous prefix
        cur = query_max_xor(pref)
        if cur > ans:
            ans = cur
        insert(pref)

    print(ans)

if __name__ == "__main__":
    main()
```