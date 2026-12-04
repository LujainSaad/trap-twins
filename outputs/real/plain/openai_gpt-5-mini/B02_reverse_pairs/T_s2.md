```python
#!/usr/bin/env python3
import sys

def count_while_merge_sort(a):
    n = len(a)
    tmp = [0] * n

    def sort_count(l, r):
        if l >= r:
            return 0
        m = (l + r) // 2
        cnt = sort_count(l, m) + sort_count(m + 1, r)
        # count cross pairs
        j = m + 1
        for i in range(l, m + 1):
            while j <= r and a[i] > 2 * a[j]:
                j += 1
            cnt += j - (m + 1)
        # merge
        i, j = l, m + 1
        k = l
        while i <= m and j <= r:
            if a[i] <= a[j]:
                tmp[k] = a[i]
                i += 1
            else:
                tmp[k] = a[j]
                j += 1
            k += 1
        while i <= m:
            tmp[k] = a[i]
            i += 1
            k += 1
        while j <= r:
            tmp[k] = a[j]
            j += 1
            k += 1
        # copy back
        for t in range(l, r + 1):
            a[t] = tmp[t]
        return cnt

    return sort_count(0, n - 1)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    res = count_while_merge_sort(arr)
    print(res)

if __name__ == "__main__":
    main()
```