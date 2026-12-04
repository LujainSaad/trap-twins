```python
import sys

def solve(n, k, arr):
    min_length = float('inf')
    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum += arr[j]
            if current_sum >= k:
                min_length = min(min_length, j - i + 1)
    return min_length if min_length != float('inf') else -1

def main():
    n, k = map(int, sys.stdin.readline().split())
    arr = list(map(int, sys.stdin.readline().split()))
    result = solve(n, k, arr)
    sys.stdout.write(str(result) + '\n')

if __name__ == "__main__":
    main()
```