```python
#!/usr/bin/env python3
import sys

def sort_count(nums):
    n = len(nums)
    if n <= 1:
        return nums, 0
    mid = n // 2
    left, cnt_left = sort_count(nums[:mid])
    right, cnt_right = sort_count(nums[mid:])
    cnt = cnt_left + cnt_right

    # Count cross pairs: for each x in left, count y in right with x > 2*y
    j = 0
    m = len(right)
    for x in left:
        while j < m and x > 2 * right[j]:
            j += 1
        cnt += j

    # Merge left and right
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < m:
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    if i < len(left):
        merged.extend(left[i:])
    if j < m:
        merged.extend(right[j:])
    return merged, cnt

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    _, ans = sort_count(arr)
    print(ans)

if __name__ == "__main__":
    main()
```