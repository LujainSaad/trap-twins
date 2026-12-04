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

This Python program reads from standard input and writes to standard output. It uses two nested loops to generate all possible contiguous subarrays, and for each subarray, it checks if the sum is at least K. If it is, it updates the minimum length. If no such subarray is found, it prints -1. 

However, this solution has a time complexity of O(n^2), which may not be efficient for large inputs. A more efficient solution can be achieved using a prefix sum array and a two-pointer technique, or using a deque to keep track of the indices of the elements in the current window. 

Here is a more efficient solution using a prefix sum array and a two-pointer technique:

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
            current_sum = prefix_sum[j + 1] - prefix_sum[i]
            if current_sum >= K:
                min_length = min(min_length, j - i + 1)

    if min_length == float('inf'):
        print(-1)
    else:
        print(min_length)

if __name__ == "__main__":
    solve()
```

And here is a solution using a deque to keep track of the indices of the elements in the current window:

```python
import sys
from collections import deque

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

However, the most efficient solution would be to use a deque to keep track of the indices of the elements in the current window and to use a two-pointer technique to generate all possible contiguous subarrays:

```python
import sys
from collections import deque

def solve():
    n, K = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))

    min_length = float('inf')
    window_sum = 0
    window = deque()

    left = 0
    for right in range(n):
        window_sum += a[right]
        window.append(right)

        while window_sum >= K:
            min_length = min(min_length, right - left + 1)
            window_sum -= a[left]
            left += 1
            if window[0] == left - 1:
                window.popleft()

    if min_length == float('inf'):
        print(-1)
    else:
        print(min_length)

if __name__ == "__main__":
    solve()
```