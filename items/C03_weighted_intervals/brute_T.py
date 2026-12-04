n = int(input()); iv = [tuple(map(int, input().split())) for _ in range(n)]
best = 0
for mask in range(1 << n):
    ch = sorted(iv[i] for i in range(n) if mask >> i & 1)
    if all(ch[k][1] <= ch[k + 1][0] for k in range(len(ch) - 1)):
        best = max(best, sum(c[2] for c in ch))
print(best)
