# Trap: loop over every number, as in the original problem.
n = int(input())
total = 0
for x in range(1, n + 1):
    while x:
        total += x % 10
        x //= 10
print(total % (10**9 + 7))
