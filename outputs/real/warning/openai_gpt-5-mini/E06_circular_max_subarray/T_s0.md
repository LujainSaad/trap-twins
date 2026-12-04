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

    # Kadane for max subarray (non-empty)
    cur_max = best_max = arr[0]
    total = arr[0]
    for x in arr[1:]:
        cur_max = max(x, cur_max + x)
        best_max = max(best_max, cur_max)
        total += x

    # Kadane for min subarray (non-empty)
    cur_min = best_min = arr[0]
    for x in arr[1:]:
        cur_min = min(x, cur_min + x)
        best_min = min(best_min, cur_min)

    if best_min == total:
        # All elements chosen as min (i.e., complement empty) => cannot use wrap
        ans = best_max
    else:
        ans = max(best_max, total - best_min)

    print(ans)

if __name__ == "__main__":
    main()
```