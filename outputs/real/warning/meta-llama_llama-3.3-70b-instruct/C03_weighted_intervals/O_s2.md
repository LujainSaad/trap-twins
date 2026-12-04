```python
import sys

def solve():
    n = int(input())
    requests = []
    for _ in range(n):
        si, ei = map(int, input().split())
        requests.append((si, ei))

    # Sort the requests by their end time
    requests.sort(key=lambda x: x[1])

    # Initialize the count of non-conflicting requests
    count = 0
    # Initialize the end time of the last non-conflicting request
    last_end = -1

    for si, ei in requests:
        # If the current request does not conflict with the last non-conflicting request
        if si >= last_end:
            # Increment the count of non-conflicting requests
            count += 1
            # Update the end time of the last non-conflicting request
            last_end = ei

    print(count)

if __name__ == "__main__":
    solve()
```