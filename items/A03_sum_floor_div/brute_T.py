n = int(input())
print(sum(1 for a in range(1, n + 1) for b in range(1, n // a + 1)))
