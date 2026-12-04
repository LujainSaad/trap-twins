To solve this problem, we need to determine the maximum number of non-overlapping jobs a satellite camera can perform. Each job has a start time (si) and an end time (ei), and the camera can only handle one job at a time. The key insight is that jobs ending at time t and starting at time t can be scheduled consecutively without conflict.

### Approach
1. **Problem Analysis**: The problem is a classic interval scheduling problem where the goal is to select the maximum number of non-overlapping intervals. The optimal strategy involves selecting jobs that finish earliest to leave more time for subsequent jobs.
2. **Intuition**: By sorting jobs based on their end times, we can efficiently select jobs in a way that each subsequent job starts after the previous one ends. This greedy approach ensures the maximum number of jobs can be scheduled.
3. **Algorithm Selection**: 
   - **Sorting**: Jobs are sorted by their end times in ascending order.
   - **Greedy Selection**: Iterate through the sorted jobs, selecting each job that starts after the end time of the last selected job.
4. **Complexity Analysis**: Sorting the jobs takes O(n log n) time, and the subsequent iteration is O(n), resulting in an overall time complexity of O(n log n), which is efficient for the given constraints (n ≤ 2·10^5).

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
        
    n = int(data[0])
    jobs = []
    index = 1
    for i in range(n):
        s = int(data[index])
        e = int(data[index+1])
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of jobs (n), followed by n pairs of start (si) and end (ei) times.
2. **Sorting Jobs**: The jobs are sorted based on their end times in ascending order. This allows us to consider jobs that finish earliest first.
3. **Greedy Selection**: We initialize `last_end` to -1 (since start times are non-negative). For each job, if its start time is greater than or equal to `last_end`, it is selected. The count of selected jobs is incremented, and `last_end` is updated to the current job's end time.
4. **Output**: The total count of selected jobs is printed, representing the maximum number of non-overlapping jobs the satellite camera can complete.

This approach efficiently maximizes the number of jobs by leveraging a greedy algorithm after sorting, ensuring optimal performance even for large input sizes.