```python
#!/usr/bin/env python3
import sys

def count_inversions(arr):
    n = len(arr)
    temp = [0] * n
    sys.setrecursionlimit(1000000)
    def _merge_count(left, right):
        # sorts arr[left:right] in place using temp, returns inversion count
        if right - left <= 1:
            return 0
        mid = (left + right) // 2
        inv = _merge_count(left, mid) + _merge_count(mid, right)
        i, j, k = left, mid, left
        while i < mid and j < right:
            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                # arr[i] > arr[j] -> all remaining from i..mid-1 are > arr[j]
                temp[k] = arr[j]
                inv += (mid - i)
                j += 1
            k += 1
        while i < mid:
            temp[k] = arr[i]
            i += 1; k += 1
        while j < right:
            temp[k] = arr[j]
            j += 1; k += 1
        # copy back
        arr[left:right] = temp[left:right]
        return inv
    return _merge_count(0, n)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    ans = count_inversions(arr)
    print(ans)

if __name__ == "__main__":
    main()
```