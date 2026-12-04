```python
#!/usr/bin/env python3
import sys

def merge_sort_count(a):
    n = len(a)
    temp = [0]*n
    sys.setrecursionlimit(1000000)
    def sort_count(l, r):
        if l >= r:
            return 0
        m = (l + r) // 2
        cnt = sort_count(l, m) + sort_count(m+1, r)
        # count cross pairs: i in [l..m], j in [m+1..r], a[i] > 2*a[j]
        p = m+1
        for i in range(l, m+1):
            while p <= r and a[i] > 2 * a[p]:
                p += 1
            cnt += p - (m+1)
        # merge
        i, j, k = l, m+1, l
        while i <= m and j <= r:
            if a[i] <= a[j]:
                temp[k] = a[i]
                i += 1
            else:
                temp[k] = a[j]
                j += 1
            k += 1
        while i <= m:
            temp[k] = a[i]
            i += 1
            k += 1
        while j <= r:
            temp[k] = a[j]
            j += 1
            k += 1
        a[l:r+1] = temp[l:r+1]
        return cnt
    return sort_count(0, n-1)

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    ans = merge_sort_count(arr)
    print(ans)

if __name__ == "__main__":
    main()
```