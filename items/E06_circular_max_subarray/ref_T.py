# Best of: an ordinary stretch, or the whole ring minus the worst stretch.
import sys
data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
cur = best = a[0]
cmin = worst = a[0]
for x in a[1:]:
    cur = max(x, cur + x)
    best = max(best, cur)
    cmin = min(x, cmin + x)
    worst = min(worst, cmin)
print(best if best < 0 else max(best, sum(a) - worst))
