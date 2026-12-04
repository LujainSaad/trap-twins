from itertools import combinations
n, S = map(int, input().split()); a = list(map(int, input().split()))
print(sum(1 for r in range(n + 1) for c in combinations(range(n), r)
          if sum(a[i] for i in c) == S) % (10**9 + 7))
