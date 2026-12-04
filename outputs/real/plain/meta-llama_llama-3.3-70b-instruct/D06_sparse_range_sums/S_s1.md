```python
import sys

def main():
    n, q = map(int, sys.stdin.readline().split())
    meters = [0] * (n + 1)

    for _ in range(q):
        query = sys.stdin.readline().split()
        if query[0] == "1":
            p, x = int(query[1]), int(query[2])
            meters[p] += x
        else:
            l, r = int(query[1]), int(query[2])
            total = sum(meters[l:r+1])
            print(total)

if __name__ == "__main__":
    main()
```