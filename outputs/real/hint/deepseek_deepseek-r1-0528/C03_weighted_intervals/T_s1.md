To solve this problem, we need to select a set of non-overlapping booking requests such that the total payment is maximized. The key challenge is efficiently processing a large number of requests (up to 200,000) with start and end times that can be as large as 10^9. 

### Approach
1. **Problem Analysis**: The problem is a classic weighted interval scheduling problem. Each request has a start time, end time, and a value. The goal is to select a subset of non-overlapping requests that maximizes the total value. Two requests conflict if their intervals overlap (a request ending at time `t` does not conflict with a request starting at `t`).

2. **Intuition**: The optimal solution involves dynamic programming (DP) where we process requests sorted by their end times. For each request, the maximum value achievable is the value of the current request plus the maximum value achievable from all requests that end before the current request starts.

3. **Algorithm Selection**: 
   - **Sorting**: Sort all requests by their end times to process them in chronological order.
   - **Coordinate Compression**: Since the start and end times can be very large (up to 10^9), we compress these coordinates into a smaller range (0 to m-1, where m is the number of unique coordinates) to efficiently use a Fenwick Tree (or Binary Indexed Tree) for range maximum queries.
   - **Fenwick Tree for Range Maximum Queries**: The Fenwick Tree helps in efficiently querying the maximum value up to a certain compressed coordinate (start time) and updating the tree with the DP value at the compressed end time.

4. **Complexity Analysis**: 
   - **Sorting Requests**: O(n log n) time.
   - **Coordinate Compression**: O(n log n) time for sorting unique coordinates.
   - **Fenwick Tree Operations**: Each update and query operation is O(log m), where m is the number of unique coordinates (up to 400,000). For n requests, the total time is O(n log m).
   - **Overall Complexity**: O(n log n + n log m) = O(n log n) since m ≤ 2n.

### Solution Code
```python
import sys

def main():
    input = sys.stdin.readline
    n = int(input())
    requests = []
    coords = set()
    for _ in range(n):
        s, e, v = map(int, input().split())
        requests.append((s, e, v))
        coords.add(s)
        coords.add(e)
    
    requests.sort(key=lambda x: x[1])
    sorted_coords = sorted(coords)
    comp_map = {coord: idx for idx, coord in enumerate(sorted_coords)}
    m = len(sorted_coords)
    
    fenw = [0] * (m + 1)
    
    def update(i, val):
        idx = i + 1
        while idx <= m:
            if fenw[idx] < val:
                fenw[idx] = val
            idx += idx & -idx
    
    def query(i):
        idx = i + 1
        res = 0
        while idx:
            if fenw[idx] > res:
                res = fenw[idx]
            idx -= idx & -idx
        return res
    
    ans = 0
    for s, e, v in requests:
        idx_s = comp_map[s]
        best = query(idx_s)
        total = v + best
        if total > ans:
            ans = total
        idx_e = comp_map[e]
        update(idx_e, total)
    
    print(ans)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read efficiently using `sys.stdin.readline` to handle large input sizes.
2. **Sorting Requests**: Requests are sorted by their end times to process them in chronological order.
3. **Coordinate Compression**: Unique start and end times are mapped to compressed indices to handle large values efficiently.
4. **Fenwick Tree Operations**: 
   - **Update**: For each request, after computing the maximum value (`total`) that includes the current request, the Fenwick Tree is updated at the compressed end time of the request.
   - **Query**: For each request, the maximum value achievable from requests ending before the current start time is queried using the Fenwick Tree.
5. **Result Calculation**: The maximum value (`ans`) is updated during the processing of each request, and the final result is printed.

This approach efficiently handles the constraints by leveraging sorting, coordinate compression, and the Fenwick Tree for optimal performance.