# Read all queries first; build a Fenwick tree only over the positions that are updated.
import sys
from bisect import bisect_left, bisect_right


def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    qs = [(int(data[2 + 3 * k]), int(data[3 + 3 * k]), int(data[4 + 3 * k])) for k in range(q)]
    pos = sorted({x for t, x, y in qs if t == 1})
    m = len(pos)
    tree = [0] * (m + 1)
    out = []

    def prefix(i):
        s = 0
        while i > 0:
            s += tree[i]
            i -= i & -i
        return s

    for t, x, y in qs:
        if t == 1:
            i = bisect_left(pos, x) + 1
            while i <= m:
                tree[i] += y
                i += i & -i
        else:
            out.append(prefix(bisect_right(pos, y)) - prefix(bisect_left(pos, x)))
    print("\n".join(map(str, out)))


main()
