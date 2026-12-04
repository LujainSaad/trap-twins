n, K = map(int, input().split()); a = list(map(int, input().split()))
print(sum(sum(a[i:j + 1]) == K for i in range(n) for j in range(i, n)))
