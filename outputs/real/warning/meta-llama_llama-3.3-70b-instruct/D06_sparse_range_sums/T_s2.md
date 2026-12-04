```python
import sys

def main():
    n, q = map(int, sys.stdin.readline().split())
    tree = [0] * (n + 1)

    def update(index, value):
        while index <= n:
            tree[index] += value
            index += index & -index

    def query(index):
        total = 0
        while index > 0:
            total += tree[index]
            index -= index & -index
        return total

    for _ in range(q):
        query_type, *args = sys.stdin.readline().split()
        if query_type == "1":
            p, x = map(int, args)
            update(p, x)
        else:
            l, r = map(int, args)
            print(query(r) - query(l - 1))

if __name__ == "__main__":
    main()
```