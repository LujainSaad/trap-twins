```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    # Kadane's algorithm
    max_ending = arr[0]
    max_so_far = arr[0]
    for x in arr[1:]:
        if max_ending + x < x:
            max_ending = x
        else:
            max_ending = max_ending + x
        if max_ending > max_so_far:
            max_so_far = max_ending
    print(max_so_far)

if __name__ == "__main__":
    main()
```