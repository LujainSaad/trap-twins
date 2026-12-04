n = int(input()); a = list(map(int, input().split()))
best = None
for i in range(n):
    s = 0
    for k in range(n):
        s += a[(i + k) % n]
        best = s if best is None else max(best, s)
print(best)
