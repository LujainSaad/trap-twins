```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]

    temp = [0] * n

    def merge_count(l, r):
        if r - l <= 1:
            return 0
        m = (l + r) // 2
        inv = merge_count(l, m) + merge_count(m, r)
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

    result = merge_count(0, n)
    print(result)

if __name__ == "__main__":
    main()
```