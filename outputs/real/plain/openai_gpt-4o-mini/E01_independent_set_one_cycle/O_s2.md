To solve the problem of maximizing the total population of villages with guard towers, we can utilize a dynamic programming approach on trees. The key idea is to use a depth-first search (DFS) to traverse the tree and maintain two states for each village:

1. The maximum population if we place a guard tower in the village.
2. The maximum population if we do not place a guard tower in the village.

Here's how we can implement this in Python:

```python
def main():
    import sys
    from collections import defaultdict
    
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    populations = list(map(int, data[1].split()))
    
    # Create an adjacency list for the tree
    tree = defaultdict(list)
    for i in range(2, n + 1):
        u, v = map(int, data[i].split())
        tree[u - 1].append(v - 1)
        tree[v - 1].append(u - 1)

    # DP arrays
    dp_with_tower = [0] * n
    dp_without_tower = [0] * n
    
    def dfs(v, parent):
        dp_with_tower[v] = populations[v]
        dp_without_tower[v] = 0
        
        for neighbor in tree[v]:
            if neighbor == parent:
                continue
            dfs(neighbor, v)
            dp_with_tower[v] += dp_without_tower[neighbor]
            dp_without_tower[v] += max(dp_with_tower[neighbor], dp_without_tower[neighbor])
    
    # Start DFS from the root (village 0)
    dfs(0, -1)
    
    # The result is the maximum of placing a tower at the root or not
    result = max(dp_with_tower[0], dp_without_tower[0])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: We read the input using `sys.stdin.read()` for efficiency, especially given the constraints. We parse the number of villages and their populations.

2. **Tree Representation**: We use a `defaultdict` to create an adjacency list representation of the tree.

3. **Dynamic Programming Arrays**: Two arrays, `dp_with_tower` and `dp_without_tower`, are initialized to store the maximum populations for each village based on whether a tower is placed there or not.

4. **DFS Function**: The `dfs` function traverses the tree:
   - If we place a tower in the current village, we add the populations of all children villages where no tower is placed.
   - If we do not place a tower in the current village, we take the maximum of either placing a tower or not in each child village.

5. **Final Result**: After the DFS completes, we print the maximum of placing a tower at the root village or not.

This approach efficiently computes the desired result in O(n) time, which is suitable given the constraints.