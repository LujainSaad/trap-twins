```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]

    temp = [0]*n

    def sort_count(l, r):
        if r - l <= 1:
            return 0
        mid = (l + r) // 2
        cnt = sort_count(l, mid) + sort_count(mid, r)

        # count cross pairs: i in [l,mid), j in [mid,r)
        j = mid
        for i in range(l, mid):
            while j < r and arr[i] > 2 * arr[j]:
                j += 1
            cnt += j - mid

        # merge step
        i = l
        j = mid
        k = l
        while i < mid and j < r:
            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                temp[k] = arr[j]
                j += 1
            k += 1
        while i < mid:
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

    result = sort_count(0, n)
    print(result)

if __name__ == "__main__":
    main()
```