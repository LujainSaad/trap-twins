```python
import sys

def max_xor_subarray(n, arr):
    max_xor = 0
    for i in range(n):
        xor = 0
        for j in range(i, n):
            xor ^= arr[j]
            max_xor = max(max_xor, xor)
    return max_xor

n = int(sys.stdin.readline())
arr = list(map(int, sys.stdin.readline().split()))

print(max_xor_subarray(n, arr))
```