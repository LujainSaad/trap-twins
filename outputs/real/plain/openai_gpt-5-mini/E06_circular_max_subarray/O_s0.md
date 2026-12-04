```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    # Kadane's algorithm
    cur = arr[0]
    ans = arr[0]
    for x in arr[1:]:
        cur = x if cur + x < x else cur + x
        if cur > ans:
            ans = cur
    print(ans)

if __name__ == "__main__":
    main()
```