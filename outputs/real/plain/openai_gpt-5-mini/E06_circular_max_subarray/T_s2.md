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
    max_ending = max_so_far = arr[0]
    min_ending = min_so_far = arr[0]
    for x in arr[1:]:
        max_ending = x if x > max_ending + x else max_ending + x
        if max_ending > max_so_far:
            max_so_far = max_ending
        min_ending = x if x < min_ending + x else min_ending + x
        if min_ending < min_so_far:
            min_so_far = min_ending
        total += x
    if min_so_far == total:
        print(max_so_far)
    else:
        print(max(max_so_far, total - min_so_far))

if __name__ == "__main__":
    main()
```