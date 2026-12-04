# Either house 1 is skipped or house n is skipped: solve two rows.
import sys
data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))


def line(b):
    take, skip = 0, 0
    for x in b:
        take, skip = skip + x, max(take, skip)
    return max(take, skip)


print(a[0] if n == 1 else max(line(a[1:]), line(a[:-1])))
