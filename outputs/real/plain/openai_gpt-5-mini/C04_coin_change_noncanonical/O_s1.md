```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    X = int(next(it))
    coins = [int(next(it)) for _ in range(n)]
    # Use greedy from largest to smallest (each coin divides next)
    coins.sort(reverse=True)
    cnt = 0
    remain = X
    for c in coins:
        if remain <= 0:
            break
        k = remain // c
        cnt += k
        remain -= k * c
    print(cnt)

if __name__ == "__main__":
    main()
```