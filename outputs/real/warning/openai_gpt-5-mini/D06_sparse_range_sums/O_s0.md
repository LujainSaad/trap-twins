```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    n = int(next(it))
    q = int(next(it))
    bit = [0] * (n + 1)
    def add(i, delta):
        while i <= n:
            bit[i] += delta
            i += i & -i
    def prefix_sum(i):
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
            add(p, x)
        else:  # t == '2'
            l = int(next(it))
            r = int(next(it))
            res = prefix_sum(r) - prefix_sum(l - 1)
            out_lines.append(str(res))
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```