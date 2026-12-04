```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = 0
    n = data[it]; it += 1
    q = data[it]; it += 1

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
        t = data[it]; it += 1
        if t == 1:
            p = data[it]; x = data[it+1]; it += 2
            bit_add(p, x)
        else:
            l = data[it]; r = data[it+1]; it += 2
            out_lines.append(str(bit_sum(r) - bit_sum(l-1)))

    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    main()
```