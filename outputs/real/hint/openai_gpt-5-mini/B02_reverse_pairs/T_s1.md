```python
#!/usr/bin/env python3
import sys

def sort_count(a, temp, l, r):
    if r - l <= 1:
        return 0
    m = (l + r) // 2
    cnt = sort_count(a, temp, l, m) + sort_count(a, temp, m, r)
    # count cross pairs: ai in left (l..m-1), aj in right (m..r-1)
    j = m
    for i in range(l, m):
        while j < r and a[i] > 2 * a[j]:
            j += 1
        cnt += j - m
    # merge
    i, k = l, l
    j = m
    while i < m and j < r:
        if a[i] <= a[j]:
            temp[k] = a[i]
            i += 1
        else:
            temp[k] = a[j]
            j += 1
        k += 1
    while i < m:
        temp[k] = a[i]; i += 1; k += 1
    while j < r:
        temp[k] = a[j]; j += 1; k += 1
    # copy back
    a[l:r] = temp[l:r]
    return cnt

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    temp = [0]*n
    ans = sort_count(a, temp, 0, n)
    print(ans)

if __name__ == "__main__":
    main()
```