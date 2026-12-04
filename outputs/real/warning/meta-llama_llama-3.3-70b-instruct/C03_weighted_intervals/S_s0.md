```python
import sys

def solve():
    n = int(input())
    jobs = []
    for _ in range(n):
        si, ei = map(int, input().split())
        jobs.append((si, ei))

    # Sort jobs by end time
    jobs.sort(key=lambda x: x[1])

    # Initialize the end time of the last job and the count of jobs
    last_end_time = -1
    job_count = 0

    # Iterate over the sorted jobs
    for si, ei in jobs:
        # If the current job starts after the last job ends, update the last end time and increment the job count
        if si >= last_end_time:
            last_end_time = ei
            job_count += 1

    print(job_count)

if __name__ == "__main__":
    solve()
```