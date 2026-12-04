To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages have towers, we can use a dynamic programming approach on trees. The key idea is to use a depth-first search (DFS) to traverse the tree and maintain two states for each village:

1. The maximum population if we place a tower in the current village.
2. The maximum population if we do not place a tower in the current village.

Here's how we can implement this:

1. **Input Reading**: Read the number of villages, their populations, and the roads connecting them.
2. **Graph Representation**: Use an adjacency list to represent the tree.
3. **Dynamic Programming with DFS**: For each village, calculate the two states recursively:
   - If we place a tower in the current village, we add its population and sum the maximum populations of its children where no tower is placed.
   - If we do not place a tower in the current village, we sum the maximum populations of its children regardless of whether they have towers or not.
4. **Result Calculation**: The result for the root village will give us the maximum population we can achieve.

Here's the complete Python program implementing the above logic:

```python
def main():
    import sys
    from collections import defaultdict

    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    populations = list(map(int, data[1].split()))
    
    # Create an adjacency list for the tree
    graph = defaultdict(list)
    
    for i in range(2, n + 1):
        u, v = map(int, data[i].split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    # DP arrays
    dp_with_tower = [0] * n
    dp_without_tower = [0] * n
    
    def dfs(v, parent):
        dp_with_tower[v] = populations[v]
        dp_without_tower[v] = 0
        
        for neighbor in graph[v]:
            if neighbor == parent:
                continue
            dfs(neighbor, v)
            dp_with_tower[v] += dp_without_tower[neighbor]
            dp_without_tower[v] += max(dp_with_tower[neighbor], dp_without_tower[neighbor])
    
    # Start DFS from the root node (0)
    dfs(0, -1)
    
    # The result is the maximum of placing a tower at the root or not
    result = max(dp_with_tower[0], dp_without_tower[0])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the tree using an adjacency list.
- We define two lists, `dp_with_tower` and `dp_without_tower`, to store the maximum populations for each village based on whether a tower is placed there or not.
- The `dfs` function recursively computes these values for each village.
- Finally, we print the maximum of the two states for the root village, which gives us the desired result.

### Complexity:
- The time complexity is O(n) since we visit each village and its connections once.
- The space complexity is also O(n) due to the storage of the graph and the DP arrays. 

This approach efficiently handles the constraints provided in the problem statement.