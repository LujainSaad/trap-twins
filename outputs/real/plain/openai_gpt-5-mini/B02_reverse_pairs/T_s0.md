```python
#!/usr/bin/env python3
import sys

def count_reverse_pairs(arr):
    n = len(arr)
    temp = [0]*n

    def merge_count(l, r):
        if r - l <= 1:
            return 0
        m = (l + r) // 2
        cnt = merge_count(l, m) + merge_count(m, r)
        # count cross pairs
        j = m
        for i in range(l, m):
            while j < r and arr[i] > 2 * arr[j]:
                j += 1
            cnt += j - m
        # merge step
        i, j = l, m
        k = l
        while i < m and j < r:
            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                temp[k] = arr[j]
                j += 1
            k += 1
        while i < m:
            temp[k] = arr[i]
            i += 1
            k += 1
        while j < r:
            temp[k] = arr[j]
            j += 1
            k += 1
        # copy back
        arr[l:r] = temp[l:r]
        return cnt

    return merge_count(0, n)

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    result = count_reverse_pairs(arr)
    print(result)

if __name__ == "__main__":
    main()
```