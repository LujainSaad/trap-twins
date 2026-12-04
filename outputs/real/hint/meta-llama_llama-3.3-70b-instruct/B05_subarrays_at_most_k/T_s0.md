```python
import sys

def count_subarrays(n, k, arr):
    count = 0
    for i in range(n):
        total = 0
        for j in range(i, n):
            total += arr[j]
            if total <= k:
                count += 1
            else:
                break
    return count

def main():
    n, k = map(int, sys.stdin.readline().split())
    arr = list(map(int, sys.stdin.readline().split()))
    print(count_subarrays(n, k, arr))

if __name__ == "__main__":
    main()
```