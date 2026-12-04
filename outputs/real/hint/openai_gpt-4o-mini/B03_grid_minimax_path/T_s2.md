To solve the problem of finding the minimum possible cost of a walk on a grid where the cost is defined as the maximum height encountered during the walk, we can utilize a binary search combined with a breadth-first search (BFS) or depth-first search (DFS) approach.

Here's a step-by-step breakdown of the solution:

1. **Binary Search on Cost**: We will perform a binary search on the possible maximum heights (costs) from the minimum height in the grid to the maximum height. The idea is to check if there exists a valid path from the top-left corner to the bottom-right corner for a given maximum height.

2. **Path Validation**: For each mid-point in our binary search, we will use BFS to explore if we can reach the bottom-right corner from the top-left corner without stepping on any cell that exceeds the current mid-point height.

3. **Implementation**: We will implement the binary search and the BFS in a single function. The BFS will be used to check if a path exists under the constraints of the current maximum height.

Here's the complete Python program implementing the above logic:

```python
from collections import deque

def canReach(g, h, w, max_height):
    # BFS to check if we can reach (h-1, w-1) from (0, 0) with max height constraint
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    queue = deque([(0, 0)])
    visited = [[False] * w for _ in range(h)]
    visited[0][0] = True
    
    while queue:
        x, y = queue.popleft()
        if x == h - 1 and y == w - 1:
            return True
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w and not visited[nx][ny] and g[nx][ny] <= max_height:
                visited[nx][ny] = True
                queue.append((nx, ny))
    
    return False

def minimumCost(g):
    h = len(g)
    w = len(g[0])
    
    # Determine the range for binary search
    low, high = min(min(row) for row in g), max(max(row) for row in g)
    
    while low < high:
        mid = (low + high) // 2
        if canReach(g, h, w, mid):
            high = mid  # Try for a smaller maximum height
        else:
            low = mid + 1  # Increase the minimum height
    
    return low

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    g = [list(map(int, line.split())) for line in data[1:h + 1]]
    
    result = minimumCost(g)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **canReach Function**: This function performs a BFS to check if we can reach the bottom-right corner of the grid from the top-left corner without stepping on cells that exceed the specified maximum height.
- **minimumCost Function**: This function implements the binary search over the possible heights. It adjusts the search range based on whether a valid path exists for the current mid-point height.
- **main Function**: This function handles input reading and invokes the `minimumCost` function to compute and print the result.

### Complexity:
- The time complexity of the binary search is O(log(max_height)) and for each BFS, it is O(h * w). Thus, the overall complexity is O(h * w * log(max_height)), which is efficient given the constraints.