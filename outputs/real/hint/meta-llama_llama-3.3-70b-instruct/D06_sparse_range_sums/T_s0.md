```python
import sys

def main():
    n, q = map(int, sys.stdin.readline().split())
    counter = {}

    for _ in range(q):
        query = sys.stdin.readline().split()
        if query[0] == "1":
            p, x = int(query[1]), int(query[2])
            if p in counter:
                counter[p] += x
            else:
                counter[p] = x
        else:
            l, r = int(query[1]), int(query[2])
            total = sum(counter.get(i, 0) for i in range(l, r + 1))
            print(total)

if __name__ == "__main__":
    main()
```