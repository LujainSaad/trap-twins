a, n, m = map(int, input().split())
print(sum(a**i for i in range(n)) % m)
