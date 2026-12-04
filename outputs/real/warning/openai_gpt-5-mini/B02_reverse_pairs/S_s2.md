```python
#!/usr/bin/env python3
import sys

def count_inversions(arr):
    n = len(arr)
    temp = [0]*n

    def _merge_count(l, r):
        if r - l <= 1:
            return 0
        m = (l + r) // 2
        cnt = _merge_count(l, m) + _merge_count(m, r)
        i, j, k = l, m, l
        while i < m and j < r:
            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                # arr[i] > arr[j], all elements from i..m-1 form inversions with arr[j]
                temp[k] = arr[j]
                cnt += m - i
                j += 1
            k += 1
        while i < m:
            temp[k] = arr[i]
            i += 1; k += 1
        while j < r:
            temp[k] = arr[j]
            j += 1; k += 1
        arr[l:r] = temp[l:r]
        return cnt

    return _merge_count(0, n)

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    h = data[1:1+n]
    res = count_inversions(h)
    print(res)

if __name__ == "__main__":
    main()
```