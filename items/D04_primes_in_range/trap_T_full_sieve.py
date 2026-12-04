# Trap: sieve everything up to R, as in the original problem.
L, R = map(int, input().split())
s = bytearray([1]) * (R + 1)
s[0] = 0
if R >= 1:
    s[1] = 0
for p in range(2, int(R**0.5) + 1):
    if s[p]:
        s[p * p::p] = bytes(len(range(p * p, R + 1, p)))
print(sum(s[L:]))
