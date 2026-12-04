To solve this problem, we need to determine the maximum number of non-overlapping jobs a satellite camera can complete. The camera can only handle one job at a time, and each job has a start time (si) and end time (ei). The goal is to select the largest possible set of jobs such that no two jobs overlap in time.

### Approach
The optimal approach to solve this problem is to use a greedy algorithm. The key idea is to sort the jobs based on their end times. By selecting the job that finishes earliest, we leave the maximum possible time available for the remaining jobs. Here's the step-by-step approach:

1. **Read Input:** The first line contains the number of jobs, `n`. The subsequent `n` lines each contain two integers representing the start time (`si`) and end time (`ei`) of each job.
2. **Sort Jobs:** Sort the jobs based on their end times in ascending order. This allows us to consider jobs that finish early first.
3. **Select Jobs:** Initialize a counter to zero and set the current end time to a value lower than any start time (e.g., -1). Iterate through the sorted jobs:
   - For each job, if its start time is greater than or equal to the current end time, it can be scheduled without overlapping. Increment the counter and update the current end time to the end time of the selected job.
4. **Output Result:** The counter will hold the maximum number of non-overlapping jobs that can be scheduled.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    jobs = []
    index = 1
    for i in range(n):
        s = int(data[index])
        e = int(data[index + 1])
        index += 2
        jobs.append((s, e))
    
    jobs.sort(key=lambda x: x[1])
    
    count = 0
    current_end = -1
    
    for s, e in jobs:
        if s >= current_end:
            count += 1
            current_end = e
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input:** The input is read all at once for efficiency, especially given the constraints. The first value is the number of jobs, `n`. The subsequent values are pairs of start and end times for each job.
2. **Sorting Jobs:** The jobs are sorted based on their end times. This sorting ensures that we always consider the job that finishes earliest first, which is crucial for maximizing the number of jobs we can schedule.
3. **Greedy Selection:** We iterate through the sorted jobs. For each job, if its start time is at or after the end time of the last scheduled job, it is included in the schedule. The counter is incremented, and the current end time is updated to the end time of the newly scheduled job.
4. **Output:** The final value of the counter, representing the maximum number of non-overlapping jobs, is printed.

This approach efficiently solves the problem in O(n log n) time due to the sorting step, followed by a linear pass through the jobs, making it suitable for large input sizes as specified.