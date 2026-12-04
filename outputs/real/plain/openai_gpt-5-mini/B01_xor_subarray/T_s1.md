```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]

    MAXB = 30  # bits 29..0

    left = [-1]
    right = [-1]

    def new_node():
        left.append(-1)
        right.append(-1)
        return len(left) - 1

    # insert number into trie
    def insert(x):
        node = 0
        for k in range(MAXB-1, -1, -1):
            b = (x >> k) & 1
            if b == 0:
                nxt = left[node]
                if nxt == -1:
                    nxt = new_node()
                    left[node] = nxt
                node = nxt
            else:
                nxt = right[node]
                if nxt == -1:
                    nxt = new_node()
                    right[node] = nxt
                node = nxt

    # query maximum xor with x from numbers in trie
    def query(x):
        node = 0
        res = 0
        for k in range(MAXB-1, -1, -1):
            b = (x >> k) & 1
            # prefer opposite bit
            if b == 0:
                if right[node] != -1:
                    res |= (1 << k)
                    node = right[node]
                else:
                    node = left[node]
            else:
                if left[node] != -1:
                    res |= (1 << k)
                    node = left[node]
                else:
                    node = right[node]
        return res

    prefix = 0
    insert(0)
    ans = 0
    for val in a:
        prefix ^= val
        q = query(prefix)
        if q > ans:
            ans = q
        insert(prefix)

    print(ans)

if __name__ == "__main__":
    main()
```