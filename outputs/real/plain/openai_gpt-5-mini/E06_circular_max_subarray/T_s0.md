```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    # Kadane for max subarray
    cur_max = a[0]
    max_sub = a[0]
    for x in a[1:]:
        cur_max = x if cur_max < 0 and x > cur_max + x else max(cur_max + x, x)
        # The above line ensures correct max; but simpler:
        # cur_max = max(x, cur_max + x)
        # However we keep as is for clarity
        if cur_max > max_sub:
            max_sub = cur_max
    # Kadane for min subarray
    cur_min = a[0]
    min_sub = a[0]
    for x in a[1:]:
        cur_min = min(x, cur_min + x)
        if cur_min < min_sub:
            min_sub = cur_min
    total = sum(a)
    if min_sub == total:
        ans = max_sub
    else:
        ans = max(max_sub, total - min_sub)
    print(ans)

if __name__ == "__main__":
    main()
```