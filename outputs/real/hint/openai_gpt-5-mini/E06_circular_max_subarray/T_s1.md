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
    total = 0
    max_ending = max_so_far = arr[0]
    min_ending = min_so_far = arr[0]
    total = arr[0]
    for x in arr[1:]:
        total += x
        max_ending = max(x, max_ending + x)
        if max_ending > max_so_far:
            max_so_far = max_ending
        min_ending = min(x, min_ending + x)
        if min_ending < min_so_far:
            min_so_far = min_ending
    # If all elements are chosen as min subarray (i.e., min_so_far == total), wrapping would be empty -> invalid
    if min_so_far == total:
        print(max_so_far)
    else:
        print(max(max_so_far, total - min_so_far))

if __name__ == "__main__":
    main()
```