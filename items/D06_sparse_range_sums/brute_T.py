import sys
data = sys.stdin.read().split()
n, q = int(data[0]), int(data[1])
a = {}
for k in range(q):
    t, x, y = int(data[2 + 3 * k]), int(data[3 + 3 * k]), int(data[4 + 3 * k])
    if t == 1:
        a[x] = a.get(x, 0) + y
    else:
        print(sum(v for p, v in a.items() if x <= p <= y))
