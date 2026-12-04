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

    # Binary trie using compact arrays for children (signed 32-bit ints)
    ch0 = array('i', [-1])
    ch1 = array('i', [-1])

    def new_node():
        ch0.append(-1)
        ch1.append(-1)
        return len(ch0) - 1

    # insert value x into trie
    def insert(x):
        node = 0
        for b in range(29, -1, -1):
            bit = (x >> b) & 1
            if bit == 0:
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

    # query maximum xor with x among values in trie
    def query(x):
        node = 0
        res = 0
        for b in range(29, -1, -1):
            bit = (x >> b) & 1
            # prefer opposite bit to maximize XOR
            if bit == 0:
                if ch1[node] != -1:
                    res |= (1 << b)
                    node = ch1[node]
                else:
                    node = ch0[node]
            else:
                if ch0[node] != -1:
                    res |= (1 << b)
                    node = ch0[node]
                else:
                    node = ch1[node]
        return res

    # initialize trie with prefix 0
    insert(0)
    prefix = 0
    best = 0
    for val in a:
        prefix ^= val
        cur = query(prefix)
        if cur > best:
            best = cur
        insert(prefix)

    sys.stdout.write(str(best))

if __name__ == "__main__":
    main()
```