```python
#!/usr/bin/env python3
import sys
from array import array

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]

    B = 30  # bits 29..0, since 0 <= ai < 2^30

    left = array('i', [-1])
    right = array('i', [-1])

    def new_node():
        left.append(-1)
        right.append(-1)
        return len(left) - 1

    def insert(x):
        node = 0
        for k in range(B-1, -1, -1):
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

    def query(x):
        node = 0
        res = 0
        for k in range(B-1, -1, -1):
            b = (x >> k) & 1
            want = 1 - b
            # try to go to the branch that maximizes XOR (opposite bit)
            if want == 0:
                nxt = left[node]
            else:
                nxt = right[node]
            if nxt != -1:
                res |= (1 << k)
                node = nxt
            else:
                # go to the other branch if exists
                if want == 0:
                    other = right[node]
                else:
                    other = left[node]
                if other != -1:
                    node = other
                else:
                    # should not happen if trie is non-empty and fully built along depths
                    break
        return res

    insert(0)  # prefix xor 0 for subarrays starting at 1
    pref = 0
    ans = 0
    for v in a:
        pref ^= v
        cur = query(pref)
        if cur > ans:
            ans = cur
        insert(pref)

    print(ans)

if __name__ == "__main__":
    main()
```