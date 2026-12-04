To solve this problem, we need to select a set of non-overlapping booking requests such that the total payment is maximized. The key challenge is efficiently handling the large constraints (up to 200,000 requests and time values up to 10^9) by leveraging coordinate compression and a Fenwick Tree (or Binary Indexed Tree) for range maximum queries.

### Approach
1. **Problem Analysis**: The problem involves selecting non-overlapping intervals (booking requests) where each interval has an associated value. The goal is to maximize the sum of values of selected intervals. Two intervals overlap if one starts before the other ends (excluding exact matches where one ends as the other starts).

2. **Intuition**: The solution involves dynamic programming where we process intervals sorted by their end times. For each interval, the maximum value achievable is the value of the current interval plus the maximum value achievable from intervals that end before the current interval starts. 

3. **Algorithm Selection**: 
   - **Coordinate Compression**: Since the time values can be very large (up to 10^9), we compress the start and end times into a smaller range (0 to 2*10^5) to facilitate efficient indexing.
   - **Fenwick Tree for Range Maximum Queries**: This data structure allows us to efficiently query the maximum value in a compressed range (from 0 to the start time of the current interval) and update the value at the end time of the current interval. The Fenwick Tree is chosen for its efficiency in handling point updates and prefix maximum queries in logarithmic time.

4. **Complexity Analysis**: 
   - **Sorting Intervals**: Sorting the intervals by end time takes O(n log n) time.
   - **Coordinate Compression**: Sorting and mapping the coordinates take O(n log n) time.
   - **Processing Intervals**: For each interval, we perform a query and an update operation on the Fenwick Tree, each taking O(log m) time, where m is the number of distinct coordinates (up to 400,000). Thus, the total time complexity is O(n log m), which is efficient for the given constraints.

### Solution Code
```python
class Fenw:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (self.n + 1)
    
    def update(self, index, val):
        i = index + 1
        while i <= self.n:
            if val > self.tree[i]:
                self.tree[i] = val
            i += i & -i
    
    def query(self, index):
        i = index + 1
        res = 0
        while i:
            if self.tree[i] > res:
                res = self.tree[i]
            i -= i & -i
        return res

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    events = []
    coords = set()
    index = 1
    for i in range(n):
        s = int(data[index])
        e = int(data[index + 1])
        v = int(data[index + 2])
        index += 3
        events.append((s, e, v))
        coords.add(s)
        coords.add(e)
    
    coords = sorted(coords)
    comp_map = {x: i for i, x in enumerate(coords)}
    m = len(coords)
    fenw = Fenw(m)
    
    events.sort(key=lambda x: x[1])
    
    ans = 0
    for s, e, v in events:
        idx_s = comp_map[s]
        best = fenw.query(idx_s)
        current = v + best
        if current > ans:
            ans = current
        idx_e = comp_map[e]
        fenw.update(idx_e, current)
        
    print(ans)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints.
2. **Coordinate Compression**: All unique start and end times are collected, sorted, and mapped to compressed indices (0 to m-1) to handle large time values efficiently.
3. **Sorting Intervals**: The booking requests are sorted by their end times to facilitate processing in chronological order.
4. **Fenwick Tree Operations**: 
   - **Query**: For each interval, the maximum value achievable from intervals ending before the current interval's start time is queried.
   - **Update**: The value of the current interval (its value plus the queried maximum) is updated at its end time in the Fenwick Tree.
5. **Tracking Maximum Value**: The maximum value encountered during processing is tracked and printed as the result.

This approach efficiently handles the large input size by leveraging coordinate compression and the Fenwick Tree for optimal range queries and updates, ensuring the solution is both correct and performant.