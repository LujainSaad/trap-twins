```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    if len(arr) < 2:
        print(0)
        return
    arr.sort(reverse=True)
    print(arr[0] * arr[1])

if __name__ == "__main__":
    main()
```