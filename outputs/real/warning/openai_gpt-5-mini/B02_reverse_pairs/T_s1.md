```python
#!/usr/bin/env python3
import sys

def merge_count(arr, l, r):
    if r - l <= 1:
        return 0
    m = (l + r) // 2
    cnt = merge_count(arr, l, m) + merge_count(arr, m, r)
    # count cross pairs: i in [l,m), j in [m,r)
    j = m
    for i in range(l, m):
        while j < r and arr[i] > 2 * arr[j]:
            j += 1
        cnt += j - m
    # merge step
    tmp = []
    i, j = l, m
    while i < m and j < r:
        if arr[i] <= arr[j]:
            tmp.append(arr[i]); i += 1
        else:
            tmp.append(arr[j]); j += 1
    if i < m:
        tmp.extend(arr[i:m])
    if j < r:
        tmp.extend(arr[j:r])
    arr[l:r] = tmp
    return cnt

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    ans = merge_count(a, 0, n)
    print(ans)

if __name__ == "__main__":
    main()
```