```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]

    temp = [0] * n

    sys.setrecursionlimit(1 << 20)

    def sort_count(l, r):
        if r - l <= 1:
            return 0
        m = (l + r) // 2
        inv = sort_count(l, m) + sort_count(m, r)
        i, j, k = l, m, l
        while i < m and j < r:
            if a[i] <= a[j]:
                temp[k] = a[i]
                i += 1
            else:
                temp[k] = a[j]
                j += 1
                inv += m - i
            k += 1
        while i < m:
            temp[k] = a[i]
            i += 1
            k += 1
        while j < r:
            temp[k] = a[j]
            j += 1
            k += 1
        a[l:r] = temp[l:r]
        return inv

    ans = sort_count(0, n)
    print(ans)

if __name__ == "__main__":
    main()
```