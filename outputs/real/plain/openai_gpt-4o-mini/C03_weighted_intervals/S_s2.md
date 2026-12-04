To solve the problem of scheduling the maximum number of non-overlapping jobs for a satellite camera, we can use a greedy algorithm. The key idea is to always choose the job that finishes the earliest and is compatible with the jobs we have already selected. This approach ensures that we leave as much room as possible for subsequent jobs.

Here's a step-by-step breakdown of the solution:

1. **Input Reading**: We will read the number of jobs and their respective start and end times.
2. **Sorting**: We will sort the jobs based on their end times. If two jobs have the same end time, the order of start times does not matter for our greedy choice.
3. **Job Selection**: We will iterate through the sorted jobs and select a job if its start time is greater than or equal to the end time of the last selected job.
4. **Count**: We will maintain a count of the selected jobs.

Here's the complete Python program implementing the above logic:

```python
def max_jobs(n, jobs):
    # Sort jobs by their end time (ei)
    jobs.sort(key=lambda x: x[1])
    
    count = 0
    last_end_time = 0
    
    for start, end in jobs:
        if start >= last_end_time:
            count += 1
            last_end_time = end
            
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().strip().splitlines()
    
    n = int(data[0])
    jobs = []
    
    for i in range(1, n + 1):
        s, e = map(int, data[i].split())
        jobs.append((s, e))
    
    result = max_jobs(n, jobs)
    print(result)
```

### Explanation of the Code:
- The `max_jobs` function takes the number of jobs and a list of job intervals.
- It sorts the jobs based on their end times using the `sort` method with a custom key.
- It initializes a counter `count` to track the number of jobs that can be scheduled and `last_end_time` to track the end time of the last scheduled job.
- It iterates through each job, checking if the start time of the current job is greater than or equal to `last_end_time`. If so, it increments the count and updates `last_end_time`.
- Finally, the main block reads input, processes it, and prints the result.

### Complexity:
- The sorting step takes \(O(n \log n)\), and the iteration through the jobs takes \(O(n)\), making the overall time complexity \(O(n \log n)\), which is efficient for the input limits provided.