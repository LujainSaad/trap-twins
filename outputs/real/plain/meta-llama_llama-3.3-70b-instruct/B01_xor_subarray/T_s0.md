```python
import sys

def read_ints():
    return list(map(int, sys.stdin.readline().split()))

def max_xor_subarray(n, arr):
    max_xor = 0
    for i in range(n):
        xor = 0
        for j in range(i, n):
            xor ^= arr[j]
            max_xor = max(max_xor, xor)
    return max_xor

def main():
    n = int(sys.stdin.readline())
    arr = read_ints()
    print(max_xor_subarray(n, arr))

if __name__ == "__main__":
    main()
```