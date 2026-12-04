```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    vals = list(map(int, data[1:1+n]))
    prev = 0  # dp[i-2]
    curr = 0  # dp[i-1]
    for x in vals:
        new = curr if curr > prev + x else prev + x
        prev, curr = curr, new
    print(curr)

if __name__ == "__main__":
    main()
```