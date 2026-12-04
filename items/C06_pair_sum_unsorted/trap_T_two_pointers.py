# Trap: two pointers, valid only for sorted input.
import sys
data = sys.stdin.read().split()
n, K = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
l, r = 0, n - 1
count = 0
while l < r:
    s = a[l] + a[r]
    if s < K:
        l += 1
    elif s > K:
        r -= 1
    elif a[l] == a[r]:
        m = r - l + 1
        count += m * (m - 1) // 2
        break
    else:
        cl = 1
        while l + cl < r and a[l + cl] == a[l]:
            cl += 1
        cr = 1
        while r - cr > l and a[r - cr] == a[r]:
            cr += 1
        count += cl * cr
        l += cl
        r -= cr
print(count)
