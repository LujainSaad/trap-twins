```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    # Read array elements; there should be n of them
    # If fewer provided, it'll raise StopIteration — assuming input is valid per statement.
    a0 = int(next(it))
    current_max = a0
    global_max = a0
    for _ in range(n-1):
        x = int(next(it))
        # Kadane's update
        if current_max + x < x:
            current_max = x
        else:
            current_max = current_max + x
        if current_max > global_max:
            global_max = current_max
    print(global_max)

if __name__ == "__main__":
    main()
```