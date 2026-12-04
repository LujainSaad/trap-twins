```python
import sys

# Read the number of requests
n = int(sys.stdin.readline())

# Read the requests
requests = []
for _ in range(n):
    si, ei = map(int, sys.stdin.readline().split())
    requests.append((si, ei))

# Sort the requests by end time
requests.sort(key=lambda x: x[1])

# Initialize the count of chosen requests and the end time of the last chosen request
count = 0
last_end_time = -1

# Iterate over the sorted requests
for si, ei in requests:
    # If the current request does not conflict with the last chosen request, choose it
    if si >= last_end_time:
        count += 1
        last_end_time = ei

# Print the maximum number of requests
print(count)
```