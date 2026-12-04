To solve the problem of maximizing the number of non-overlapping jobs that a satellite camera can handle, we can use a greedy algorithm approach. The key idea is to always select the job that finishes the earliest, which allows us to leave as much room as possible for subsequent jobs.

Here's a step-by-step breakdown of the approach:

1. **Input Parsing**: Read the number of jobs and their respective start and end times.
2. **Sorting**: Sort the jobs based on their end times. If two jobs have the same end time, the order doesn't matter for our purpose.
3. **Greedy Selection**: Iterate through the sorted jobs and select a job if its start time is greater than or equal to the end time of the last selected job.
4. **Count the Selected Jobs**: Maintain a count of how many jobs have been selected.

This approach is efficient with a time complexity of O(n log n) due to the sorting step, followed by a linear scan of the jobs.

Here is the complete Python program implementing the above logic:

```python
def max_jobs(n, jobs):
    # Sort jobs by their end time
    jobs.sort(key=lambda x: x[1])
    
    count = 0
    last_end_time = -1
    
    for start, end in jobs:
        # If the job starts after or when the last selected job ends
        if start >= last_end_time:
            count += 1
            last_end_time = end  # Update the end time to the current job's end time
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    jobs = []
    
    for i in range(1, n + 1):
        si, ei = map(int, data[i].split())
        jobs.append((si, ei))
    
    result = max_jobs(n, jobs)
    print(result)
```

### Explanation of the Code:
- We define a function `max_jobs` that takes the number of jobs and a list of job tuples (start time, end time).
- The jobs are sorted based on their end times using `sort()`.
- We initialize a counter `count` to keep track of the number of jobs selected and `last_end_time` to track the end time of the last selected job.
- We loop through each job, checking if it can be selected based on its start time compared to `last_end_time`.
- Finally, we read input from standard input, parse it, and call the `max_jobs` function, printing the result.

This program efficiently computes the maximum number of non-overlapping jobs that can be scheduled for the satellite camera.