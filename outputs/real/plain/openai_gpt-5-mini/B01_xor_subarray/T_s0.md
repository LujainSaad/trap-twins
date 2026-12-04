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

    # Trie using two arrays for child 0 and child 1 (array of signed 32-bit ints)
    ch0 = array('i', [-1])
    ch1 = array('i', [-1])

    def new_node():
        ch0.append(-1)
        ch1.append(-1)
        return len(ch0) - 1

    def insert(x):
        node = 0
        for k in range(29, -1, -1):
            b = (x >> k) & 1
            if b == 0:
                nxt = ch0[node]
                if nxt == -1:
                    nxt = new_node()
                    ch0[node] = nxt
                node = nxt
            else:
                nxt = ch1[node]
                if nxt == -1:
                    nxt = new_node()
                    ch1[node] = nxt
                node = nxt

    def query_max_xor(x):
        node = 0
        res = 0
        for k in range(29, -1, -1):
            b = (x >> k) & 1
            # prefer opposite bit to maximize XOR
            if b == 0:
                if ch1[node] != -1:
                    res |= (1 << k)
                    node = ch1[node]
                else:
                    node = ch0[node]
            else:
                if ch0[node] != -1:
                    res |= (1 << k)
                    node = ch0[node]
                else:
                    node = ch1[node]
        return res

    # initialize trie with prefix xor 0
    insert(0)
    pref = 0
    ans = 0
    for val in a:
        pref ^= val
        cand = query_max_xor(pref)
        if cand > ans:
            ans = cand
        insert(pref)

    print(ans)

if __name__ == "__main__":
    main()
```