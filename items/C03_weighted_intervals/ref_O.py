import sys
data = sys.stdin.read().split()
n = int(data[0])
iv = sorted((int(data[2 + 2 * i]), int(data[1 + 2 * i])) for i in range(n))  # (end, start)
last, cnt = -1, 0
for e, s in iv:
    if s >= last:
        cnt += 1
        last = e
print(cnt)
