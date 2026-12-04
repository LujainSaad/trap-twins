```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]

    temp = [0]*n

    sys.setrecursionlimit(1000000)
    def merge_count(l, r):
        # sort a[l:r] and return count of pairs (i,j) with i in [l,m), j in [m,r) and a[i] > 2*a[j]
        if r - l <= 1:
            return 0
        m = (l + r) // 2
        cnt = merge_count(l, m) + merge_count(m, r)
        # count cross pairs
        j = m
        for i in range(l, m):
            while j < r and a[i] > 2 * a[j]:
                j += 1
            cnt += j - m
        # merge
        i, j = l, m
        k = l
        while i < m and j < r:
            if a[i] <= a[j]:
                temp[k] = a[i]
                i += 1
            else:
                temp[k] = a[j]
                j += 1
            k += 1
        while i < m:
            temp[k] = a[i]
            i += 1; k += 1
        while j < r:
            temp[k] = a[j]
            j += 1; k += 1
        # copy back
        a[l:r] = temp[l:r]
        return cnt

    result = merge_count(0, n)
    print(result)

if __name__ == "__main__":
    main()
```