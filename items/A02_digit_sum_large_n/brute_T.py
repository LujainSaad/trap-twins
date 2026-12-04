n = int(input())
print(sum(sum(map(int, str(x))) for x in range(1, n + 1)) % (10**9 + 7))
