```python
import sys

def solve():
    n = int(input())
    jobs = []
    for _ in range(n):
        si, ei = map(int, input().split())
        jobs.append((si, ei))

    # Sort the jobs by their end time
    jobs.sort(key=lambda x: x[1])

    # Initialize the count of completed jobs and the end time of the last job
    count = 0
    last_end_time = -1

    # Iterate over the sorted jobs
    for si, ei in jobs:
        # If the current job starts after the last job ends, increment the count and update the last end time
        if si >= last_end_time:
            count += 1
            last_end_time = ei

    print(count)

if __name__ == "__main__":
    solve()
```