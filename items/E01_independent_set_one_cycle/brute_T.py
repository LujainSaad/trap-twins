n = int(input()); w = list(map(int, input().split()))
e = [tuple(map(int, input().split())) for _ in range(n)]
best = 0
for mask in range(1 << n):
    if all(not (mask >> (u - 1) & 1 and mask >> (v - 1) & 1) for u, v in e):
        best = max(best, sum(w[i] for i in range(n) if mask >> i & 1))
print(best)
