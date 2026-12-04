```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    try:
        n = int(next(it))
    except StopIteration:
        return
    q = int(next(it))
    bit = [0] * (n + 1)
    def bit_add(i, v):
        while i <= n:
            bit[i] += v
            i += i & -i
    def bit_sum(i):
        s = 0
        while i > 0:
            s += bit[i]
            i -= i & -i
        return s

    out_lines = []
    for _ in range(q):
        t = next(it).decode()
        if t == '1':
            p = int(next(it))
            x = int(next(it))
            bit_add(p, x)
        else:  # t == '2'
            l = int(next(it))
            r = int(next(it))
            res = bit_sum(r) - bit_sum(l - 1)
            out_lines.append(str(res))
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```