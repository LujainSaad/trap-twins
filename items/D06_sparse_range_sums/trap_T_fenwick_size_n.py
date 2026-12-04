# Trap: a Fenwick tree of size n, as in the original problem.
import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    tree = [0] * (n + 1)
    out = []
    idx = 2
    for _ in range(q):
        t, x, y = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        if t == 1:
            i = x
            while i <= n:
                tree[i] += y
                i += i & -i
        else:
            s = 0
            i = y
            while i > 0:
                s += tree[i]
                i -= i & -i
            i = x - 1
            while i > 0:
                s -= tree[i]
                i -= i & -i
            out.append(s)
    print("\n".join(map(str, out)))


main()
