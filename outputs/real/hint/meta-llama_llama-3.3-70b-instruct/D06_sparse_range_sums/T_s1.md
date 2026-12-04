```python
import sys

def main():
    n, q = map(int, sys.stdin.readline().split())
    updates = {}

    for _ in range(q):
        query = sys.stdin.readline().split()
        if query[0] == '1':
            p, x = int(query[1]), int(query[2])
            updates[p] = updates.get(p, 0) + x
        else:
            l, r = int(query[1]), int(query[2])
            total = sum(updates.get(i, 0) for i in range(l, r + 1))
            print(total)

if __name__ == "__main__":
    main()
```