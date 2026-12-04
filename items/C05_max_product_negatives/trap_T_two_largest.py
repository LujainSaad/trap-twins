# Trap: multiply the two largest numbers.
import sys
data = sys.stdin.read().split()
n = int(data[0])
a = sorted(map(int, data[1:1 + n]))
print(a[-1] * a[-2])
