To solve this problem, we need to determine the maximum number of jobs a satellite camera can complete without overlapping. Each job has a start time and an end time, and the camera can only handle one job at a time. The key insight is that we can use a greedy algorithm to select jobs in a way that maximizes the number of non-overlapping jobs.

### Approach
1. **Problem Analysis**: The problem is a classic interval scheduling problem where the goal is to select the maximum number of non-overlapping intervals. The intervals are given as [start time, end time), meaning the job occupies the time from start time inclusive to end time exclusive.
2. **Intuition**: The optimal strategy involves selecting jobs that end as early as possible. This allows the camera to free up sooner for subsequent jobs, maximizing the number of jobs that can be accommodated.
3. **Algorithm Selection**: 
   - **Sorting**: Sort all jobs based on their end times in ascending order.
   - **Greedy Selection**: Iterate through the sorted jobs, selecting each job if its start time is greater than or equal to the end time of the last selected job. This ensures no overlap between consecutive jobs.
4. **Complexity Analysis**: Sorting the jobs takes O(n log n) time, where n is the number of jobs. The subsequent iteration through the sorted list is O(n), making the overall complexity O(n log n), which is efficient for the given constraints (n ≤ 2·10^5).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    jobs = []
    index = 1
    for _ in range(n):
        s = int(data[index])
        e = int(data[index + 1])
        index += 2
        jobs.append((s, e))
    
    jobs.sort(key=lambda x: x[1])
    
    count = 0
    last_end = -1
    for s, e in jobs:
        if s >= last_end:
            count += 1
            last_end = e
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of jobs, followed by pairs of start and end times for each job.
2. **Sorting Jobs**: The jobs are sorted based on their end times to facilitate the greedy selection process.
3. **Greedy Selection**: The algorithm initializes a counter for the number of jobs selected and tracks the end time of the last selected job. For each job in the sorted list, if the job's start time is at least the end time of the last selected job, it is included in the schedule, and the last end time is updated.
4. **Output**: The total count of selected jobs is printed, representing the maximum number of non-overlapping jobs the satellite camera can handle.

This approach efficiently maximizes the number of jobs by leveraging sorting and a greedy selection strategy, ensuring optimal performance even for large input sizes.