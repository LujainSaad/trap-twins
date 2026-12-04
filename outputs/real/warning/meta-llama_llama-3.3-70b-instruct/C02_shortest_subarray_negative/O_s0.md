```python
import sys

def solve():
    n, K = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))

    min_length = float('inf')
    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum += a[j]
            if current_sum >= K:
                min_length = min(min_length, j - i + 1)

    if min_length == float('inf'):
        print(-1)
    else:
        print(min_length)

if __name__ == "__main__":
    solve()
```

This program reads the input from standard input, solves the problem, and writes the result to standard output. It uses a brute-force approach to find the shortest non-empty contiguous subarray whose sum is at least K. If no such subarray exists, it prints -1. 

However, for larger inputs, this approach may be inefficient due to its O(n^2) time complexity. A more efficient approach would be to use a two-pointer technique or a prefix sum array to reduce the time complexity to O(n). 

Here's an optimized version of the program:

```python
import sys

def solve():
    n, K = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))

    prefix_sum = [0] * (n + 1)
    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + a[i]

    min_length = float('inf')
    for i in range(n):
        for j in range(i, n):
            if prefix_sum[j + 1] - prefix_sum[i] >= K:
                min_length = min(min_length, j - i + 1)

    if min_length == float('inf'):
        print(-1)
    else:
        print(min_length)

if __name__ == "__main__":
    solve()
```

This optimized version still has a time complexity of O(n^2) due to the nested loops, but it avoids the overhead of calculating the sum of the subarray in each iteration.

To further optimize the program, we can use a two-pointer technique with a deque to keep track of the indices of the elements in the current window. Here's the optimized version:

```python
import sys
from collections import deque

def solve():
    n, K = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))

    min_length = float('inf')
    window_sum = 0
    window = deque()

    for i in range(n):
        window_sum += a[i]
        window.append(i)

        while window_sum >= K:
            min_length = min(min_length, i - window[0] + 1)
            window_sum -= a[window.popleft()]

    if min_length == float('inf'):
        print(-1)
    else:
        print(min_length)

if __name__ == "__main__":
    solve()
```

This optimized version has a time complexity of O(n) and is more efficient for large inputs.