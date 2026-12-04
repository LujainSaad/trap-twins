To solve this problem, we need to find the maximum number of non-overlapping booking requests for a hall. Each request is represented by a time interval [start, end). Two requests conflict if their intervals overlap, except that an interval ending at time `t` does not conflict with an interval starting at time `t`. 

### Approach
The solution involves using a greedy algorithm that efficiently selects the maximum number of non-overlapping intervals. The key steps are:
1. **Sorting Intervals by End Time**: By sorting the intervals based on their end times, we ensure that we always consider the interval that finishes earliest first. This allows us to maximize the number of intervals we can fit subsequently.
2. **Selecting Non-Overlapping Intervals**: After sorting, we iterate through the intervals. For each interval, if its start time is greater than or equal to the end time of the last selected interval, we include it in our solution and update the last end time to the current interval's end time. This ensures no overlaps between selected intervals.

This approach works because selecting the interval that ends earliest leaves the maximum remaining time for future intervals, thus optimizing the count of non-overlapping intervals.

### Solution Code
```python
def main():
    import sys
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
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints. The first value is the number of intervals, `n`.
2. **Storing Intervals**: Each subsequent pair of values represents the start and end times of an interval. These are stored in a list of tuples.
3. **Sorting Intervals**: The intervals are sorted based on their end times in ascending order. This sorting is crucial for the greedy selection process.
4. **Greedy Selection**: We initialize `count` to 0 and `last_end` to -1 (indicating no interval has been selected yet). For each interval, if its start time is greater than or equal to `last_end`, it is selected. The `count` is incremented, and `last_end` is updated to the current interval's end time.
5. **Output Result**: The total count of selected intervals, which is the maximum number of non-overlapping intervals, is printed.

This approach efficiently solves the problem in O(n log n) time due to the sorting step, followed by a linear scan through the intervals, making it optimal for large inputs.