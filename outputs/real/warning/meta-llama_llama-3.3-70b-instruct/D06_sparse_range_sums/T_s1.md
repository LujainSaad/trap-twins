```python
import sys

def main():
    n, q = map(int, sys.stdin.readline().split())
    tree = [0] * (n + 1)

    def update(i, x):
        while i <= n:
            tree[i] += x
            i += i & -i

    def query(r):
        res = 0
        while r > 0:
            res += tree[r]
            r -= r & -r
        return res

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