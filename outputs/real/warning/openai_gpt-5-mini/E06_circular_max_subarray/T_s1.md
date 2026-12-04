```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    total = arr[0]
    curr_max = arr[0]
    max_so_far = arr[0]
    curr_min = arr[0]
    min_so_far = arr[0]
    for x in arr[1:]:
        total += x
        curr_max = x if curr_max + x < x else curr_max + x
        if curr_max > max_so_far:
            max_so_far = curr_max
        curr_min = x if curr_min + x > x else curr_min + x
        if curr_min < min_so_far:
            min_so_far = curr_min
    if min_so_far == total:
        print(max_so_far)
    else:
        print(max(max_so_far, total - min_so_far))

if __name__ == "__main__":
    main()
```