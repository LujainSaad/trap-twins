To solve this problem, we need to select the maximum number of non-overlapping intervals from a given set of booking requests. The intervals are defined by their start and end times, and two intervals conflict if they overlap. The solution involves using a greedy algorithm that efficiently selects intervals in a way that maximizes the number of non-overlapping intervals.

### Approach
1. **Problem Analysis**: The problem is a classic interval scheduling problem where the goal is to select as many non-overlapping intervals as possible. The key insight is that selecting intervals that end earliest leaves more room for subsequent intervals, thus maximizing the count.
2. **Algorithm Selection**: The optimal approach involves sorting the intervals based on their end times. By processing intervals in ascending order of their end times, we can greedily select each interval that does not conflict with the previously selected interval.
3. **Complexity Analysis**: Sorting the intervals takes O(n log n) time, where n is the number of intervals. The subsequent linear scan to select non-overlapping intervals takes O(n) time. Thus, the overall complexity is O(n log n), which is efficient for the given constraints (n ≤ 2·10^5).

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
        e = int(data[index+1])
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of intervals, followed by pairs of start and end times for each interval.
2. **Sorting Intervals**: The intervals are sorted based on their end times in ascending order. This sorting is crucial for the greedy selection process.
3. **Greedy Selection**: The algorithm initializes a counter to zero and sets the end time of the last selected interval to -1 (indicating no interval has been selected yet). It then iterates through each interval:
   - If the start time of the current interval is greater than or equal to the end time of the last selected interval, the current interval is selected. The counter is incremented, and the end time of the current interval becomes the new `last_end`.
   - Otherwise, the interval is skipped.
4. **Output Result**: The total count of selected intervals, which represents the maximum number of non-overlapping intervals, is printed.

This approach efficiently maximizes the number of non-overlapping intervals by leveraging a greedy strategy based on end times, ensuring optimal performance even for large input sizes.