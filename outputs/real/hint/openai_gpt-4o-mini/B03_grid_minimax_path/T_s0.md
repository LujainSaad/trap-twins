To solve the problem of finding the minimum possible cost of a walk from the top-left cell to the bottom-right cell of a grid, we can utilize a binary search combined with a breadth-first search (BFS) or depth-first search (DFS) approach. The key idea is to determine the minimum height that can be the maximum height encountered on a valid path from the start to the end.

Here's how we can approach the problem step-by-step:

1. **Binary Search on Height**: We will perform a binary search on the possible heights from the minimum height in the grid to the maximum height. The goal is to find the smallest height `h` such that there exists a path from the top-left to the bottom-right cell where all cells in the path have heights less than or equal to `h`.

2. **Path Finding with BFS/DFS**: For each height `mid` during the binary search, we will check if a path exists using BFS or DFS. We will only traverse cells that have heights less than or equal to `mid`.

3. **Termination**: The binary search will continue until we narrow down the minimum height that allows a valid path.

Here is the complete Python program implementing this approach:

```python
def canReachEnd(g, h, w, max_height):
    from collections import deque
    
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    queue = deque([(0, 0)])  # Start from the top-left corner
    visited = set((0, 0))
    
    while queue:
        x, y = queue.popleft()
        
        if x == h - 1 and y == w - 1:  # Reached bottom-right corner
            return True
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w and (nx, ny) not in visited and g[nx][ny] <= max_height:
                visited.add((nx, ny))
                queue.append((nx, ny))
    
    return False

def minimumCost(g, h, w):
    low, high = min(min(row) for row in g), max(max(row) for row in g)
    
    while low < high:
        mid = (low + high) // 2
        if canReachEnd(g, h, w, mid):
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
    
    result = minimumCost(g, h, w)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **canReachEnd Function**: This function checks if we can reach the bottom-right corner from the top-left corner using BFS, only traversing cells with heights less than or equal to `max_height`.
- **minimumCost Function**: This function performs binary search on the possible heights to find the minimum height that allows a valid path.
- **main Function**: This function handles input and output. It reads the grid dimensions and heights, then calls `minimumCost` to compute and print the result.

### Complexity:
- The time complexity is O((h * w) * log(max_height - min_height)), where O(h * w) is the complexity of the BFS/DFS for each height check, and log(max_height - min_height) is the complexity of the binary search over the height range. Given the constraints, this approach is efficient and feasible.