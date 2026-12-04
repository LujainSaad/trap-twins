h, w = map(int, input().split())
g = [input().strip() for _ in range(h)]
par = {}


def find(x):
    while par[x] != x:
        x = par[x]
    return x


for r in range(h):
    for c in range(w):
        if g[r][c] == "#":
            par[(r, c)] = (r, c)
for (r, c) in list(par):
    for nr, nc in (((r + 1) % h, c), (r, (c + 1) % w)):
        if (nr, nc) in par:
            a, b = find((r, c)), find((nr, nc))
            if a != b:
                par[a] = b
print(len({find(p) for p in par}))
