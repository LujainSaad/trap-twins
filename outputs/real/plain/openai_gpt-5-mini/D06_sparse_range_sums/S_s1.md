```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    q = int(next(it))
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
        typ = next(it)
        if typ == b'1':
            p = int(next(it))
            x = int(next(it))
            bit_add(p, x)
        else:  # typ == b'2'
            l = int(next(it))
            r = int(next(it))
            out_lines.append(str(bit_sum(r) - bit_sum(l - 1)))

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```