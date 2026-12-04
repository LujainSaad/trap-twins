```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    q = next(it)
    bit = [0] * (n + 1)
    def bit_add(i, delta):
        while i <= n:
            bit[i] += delta
            i += i & -i
    def bit_sum(i):
        s = 0
        while i > 0:
            s += bit[i]
            i -= i & -i
        return s

    out_lines = []
    for _ in range(q):
        t = next(it)
        a = next(it)
        b = next(it)
        if t == 1:
            # add b to position a
            bit_add(a, b)
        else:
            # sum from a to b
            res = bit_sum(b) - bit_sum(a - 1)
            out_lines.append(str(res))
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```