# The best pair is either the two largest or the two smallest numbers.
import sys
data = sys.stdin.read().split()
n = int(data[0])
a = sorted(map(int, data[1:1 + n]))
print(max(a[-1] * a[-2], a[0] * a[1]))
