# Repeated relaxation until nothing changes.
h, w = map(int, input().split())
g = [input().strip() for _ in range(h)]
INF = 10**9
d = [[INF] * w for _ in range(h)]
d[0][0] = 0
changed = True
while changed:
    changed = False
    for r in range(h):
        for c in range(w):
            if g[r][c] != "." or d[r][c] == INF:
                continue
            for nr in range(r - 1, r + 2):
                for nc in range(c - 1, c + 2):
                    if 0 <= nr < h and 0 <= nc < w and g[nr][nc] == "." and d[r][c] + 1 < d[nr][nc]:
                        d[nr][nc] = d[r][c] + 1
                        changed = True
print(d[h - 1][w - 1] if d[h - 1][w - 1] < INF else -1)
