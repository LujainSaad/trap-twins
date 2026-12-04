To solve the problem of maximizing the total fun at the office party while adhering to the constraint that no employee can be invited along with their direct manager, we can utilize a dynamic programming approach on trees. Here's a complete Python program that implements this solution:

```python
import sys
from collections import defaultdict

def dfs(node, parent):
    include_node = fun[node]  # If we include this node
    exclude_node = 0           # If we exclude this node

    for neighbor in tree[node]:
        if neighbor == parent:
            continue
        child_include, child_exclude = dfs(neighbor, node)
        include_node += child_exclude  # If we include this node, we can only add excluded children
        exclude_node += max(child_include, child_exclude)  # We can choose to include or exclude the child

    return include_node, exclude_node

# Read input
input = sys.stdin.read
data = input().splitlines()
n = int(data[0])
fun = list(map(int, data[1].split()))
tree = defaultdict(list)

for i in range(2, n + 1):
    u, v = map(int, data[i].split())
    tree[u - 1].append(v - 1)
    tree[v - 1].append(u - 1)

# Start DFS from the root (node 0)
include_root, exclude_root = dfs(0, -1)

# The answer is the maximum of including or excluding the root
print(max(include_root, exclude_root))
```

### Explanation of the Code:

1. **Input Handling**: The program reads the number of employees and their fun values. It constructs a tree using an adjacency list representation.

2. **DFS Function**: The `dfs` function is defined to traverse the tree. It takes the current node and its parent as arguments. For each node:
   - If we include the current node, we can only add the fun from its children if they are excluded.
   - If we exclude the current node, we can choose to either include or exclude each child, taking the maximum fun from each child.

3. **Recursive Calculation**: The function returns two values for each node:
   - The total fun if the node is included.
   - The total fun if the node is excluded.

4. **Final Calculation**: After the DFS completes, we compare the total fun from including or excluding the root node (node 0) and print the maximum value.

### Complexity:
- **Time Complexity**: O(n), where n is the number of employees, since we visit each node once.
- **Space Complexity**: O(n) for storing the tree structure and recursion stack.

This approach efficiently computes the maximum fun while respecting the constraints of the problem.