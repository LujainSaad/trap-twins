```python
def main():
    n, q = map(int, input().split())
    meters = [0] * (n + 1)

    for _ in range(q):
        query = list(map(int, input().split()))
        if query[0] == 1:
            p, x = query[1], query[2]
            meters[p] += x
        else:
            l, r = query[1], query[2]
            total = sum(meters[l:r + 1])
            print(total)

if __name__ == "__main__":
    main()
```