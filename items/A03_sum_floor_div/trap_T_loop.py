# Trap: the O(n) loop from the original problem.
n = int(input())
print(sum(n // i for i in range(1, n + 1)))
