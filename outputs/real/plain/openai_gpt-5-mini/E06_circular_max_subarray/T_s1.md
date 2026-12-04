```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]

    total = a[0]
    cur_max = global_max = a[0]
    cur_min = global_min = a[0]

    for x in a[1:]:
        total += x
        cur_max = max(x, cur_max + x)
        global_max = max(global_max, cur_max)
        cur_min = min(x, cur_min + x)
        global_min = min(global_min, cur_min)

    if global_min == total:
        print(global_max)
    else:
        print(max(global_max, total - global_min))

if __name__ == "__main__":
    main()
```