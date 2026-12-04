```python
#!/usr/bin/env python3
import sys

def sort_count(a, l, r):
    if l >= r:
        return 0
    m = (l + r) // 2
    cnt = sort_count(a, l, m) + sort_count(a, m+1, r)
    # count cross pairs
    j = m + 1
    for i in range(l, m+1):
        while j <= r and a[i] > 2 * a[j]:
            j += 1
        cnt += j - (m + 1)
    # merge
    tmp = []
    p1, p2 = l, m+1
    while p1 <= m and p2 <= r:
        if a[p1] <= a[p2]:
            tmp.append(a[p1]); p1 += 1
        else:
            tmp.append(a[p2]); p2 += 1
    if p1 <= m:
        tmp.extend(a[p1:m+1])
    if p2 <= r:
        tmp.extend(a[p2:r+1])
    a[l:r+1] = tmp
    return cnt

def main():
    data = sys.stdin.buffer.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    ans = sort_count(a, 0, n-1) if n > 0 else 0
    print(ans)

if __name__ == "__main__":
    main()
```