# Hash map of values seen so far, O(n).
import sys
from collections import defaultdict
data = sys.stdin.read().split()
n, K = int(data[0]), int(data[1])
seen = defaultdict(int)
count = 0
for x in map(int, data[2:2 + n]):
    count += seen[K - x]
    seen[x] += 1
print(count)
