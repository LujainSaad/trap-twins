```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]
    if n == 0:
        print(0)
        return
    if n == 1:
        print(a[0])
        return
    prev_excl = 0
    prev_incl = a[0]
    for x in a[1:]:
        curr = prev_excl + x
        # decide whether to take curr (include this) or keep prev_incl (exclude this)
        new_incl = max(prev_incl, curr)
        prev_excl = prev_incl
        prev_incl = new_incl
    print(prev_incl)

if __name__ == "__main__":
    main()
```