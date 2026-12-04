# Trap: prefix sums with a hash map, counting sums equal to K.
import sys
from collections import defaultdict
data = sys.stdin.read().split()
n, K = int(data[0]), int(data[1])
seen = defaultdict(int)
seen[0] = 1
s = 0
count = 0
for x in map(int, data[2:2 + n]):
    s += x
    count += seen[s - K]
    seen[s] += 1
print(count)
