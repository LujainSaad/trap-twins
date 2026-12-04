# Fast doubling, O(log n).
n = int(input())
M = 10**9 + 7
a, b = 0, 1  # F(0), F(1)
for bit in bin(n)[2:]:
    c = a * ((2 * b - a) % M) % M   # F(2k)
    d = (a * a + b * b) % M         # F(2k+1)
    if bit == "1":
        a, b = d, (c + d) % M
    else:
        a, b = c, d
print(a)
