To solve this problem, we need to find the maximum number of non-overlapping booking requests for a hall. Each request is represented by a time interval [start_i, end_i), and two requests conflict if their intervals overlap. The goal is to select as many non-conflicting requests as possible.

### Approach
The optimal approach to solve this problem is to use a greedy algorithm. The key idea is to sort all the booking requests based on their end times. By selecting the request that finishes earliest, we leave more time available for subsequent requests. This strategy ensures that we maximize the number of non-overlapping requests.

1. **Sorting by End Time**: We sort all the intervals in ascending order of their end times. This allows us to consider intervals that finish early first, making more room for later intervals.
2. **Greedy Selection**: We iterate through the sorted intervals and select each interval if its start time is greater than or equal to the end time of the last selected interval. This ensures that there is no overlap between consecutive selected intervals.
3. **Counting Selected Intervals**: We maintain a count of the selected intervals and update the end time of the last selected interval whenever we add a new interval to our selection.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
        
    n = int(data[0])
    intervals = []
    index = 1
    for i in range(n):
        s = int(data[index])
        e = int(data[index + 1])
        index += 2
        intervals.append((s, e))
        
    intervals.sort(key=lambda x: x[1])
    
    count = 0
    last_end = -1
    
    for s, e in intervals:
        if s >= last_end:
            count += 1
            last_end = e
            
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of booking requests, `n`.
2. **Storing Intervals**: Each subsequent pair of values represents the start and end times of a booking request. These pairs are stored in a list of tuples.
3. **Sorting Intervals**: The list of intervals is sorted based on their end times in ascending order. This sorting is crucial for the greedy selection process.
4. **Greedy Selection**: We initialize `count` to 0 and `last_end` to -1 (indicating no interval has been selected yet). For each interval in the sorted list, if the start time of the current interval is greater than or equal to `last_end`, we increment `count` and update `last_end` to the end time of the current interval.
5. **Output Result**: The total count of selected intervals, which represents the maximum number of non-overlapping booking requests, is printed.

This approach efficiently solves the problem by leveraging sorting and a linear scan, ensuring optimal performance with a time complexity of O(n log n) due to the sorting step, which is optimal for the given constraints.