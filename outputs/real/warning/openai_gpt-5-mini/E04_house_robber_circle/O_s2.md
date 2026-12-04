```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    prev_no = 0  # max sum up to previous house
    prev_yes = 0  # this will hold current max
    for x in arr:
        curr = prev_no if prev_no > prev_yes + x else prev_yes + x
        # shift
        prev_yes = prev_no
        prev_no = curr
    # prev_no holds the maximum after processing all houses
    print(prev_no)

if __name__ == "__main__":
    main()
```