```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    it = iter(data)
    try:
        n = next(it)
    except StopIteration:
        return
    q = next(it)

    bit = [0] * (n + 1)
    def bit_add(i, val):
        while i <= n:
            bit[i] += val
            i += i & -i

    def bit_sum(i):
        s = 0
        while i > 0:
            s += bit[i]
            i -= i & -i
        return s

    out_lines = []
    for _ in range(q):
        typ = next(it)
        if typ == 1:
            p = next(it); x = next(it)
            bit_add(p, x)
        else:
            l = next(it); r = next(it)
            out_lines.append(str(bit_sum(r) - bit_sum(l - 1)))

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```