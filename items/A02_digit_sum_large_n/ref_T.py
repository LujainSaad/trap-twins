# Count the contribution of each decimal position, O(log n).
n = int(input())
total = 0
p = 1
while p <= n:
    high = n // (p * 10)
    cur = (n // p) % 10
    low = n % p
    total += high * 45 * p + (cur * (cur - 1) // 2) * p + cur * (low + 1)
    p *= 10
print(total % (10**9 + 7))
