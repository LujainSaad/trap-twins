```python
import sys

def main():
    n, q = map(int, sys.stdin.readline().split())
    a = [0] * n

    for _ in range(q):
        query = sys.stdin.readline().split()
        if query[0] == '1':
            p, x = int(query[1]) - 1, int(query[2])
            a[p] += x
        else:
            l, r = int(query[1]) - 1, int(query[2]) - 1
            print(sum(a[l:r+1]))

if __name__ == "__main__":
    main()
```