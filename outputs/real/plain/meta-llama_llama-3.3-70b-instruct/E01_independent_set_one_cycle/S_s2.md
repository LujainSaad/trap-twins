```python
import sys

def dfs(node, parent, graph, fun):
    """Perform DFS traversal and calculate maximum fun."""
    # Initialize variables to store maximum fun including and excluding the current node
    include = fun[node]
    exclude = 0
    
    # Iterate over all neighbors of the current node
    for neighbor in graph[node]:
        # Skip the parent node to avoid revisiting it
        if neighbor == parent:
            continue
        
        # Recursively calculate maximum fun for the neighbor
        child_include, child_exclude = dfs(neighbor, node, graph, fun)
        
        # Update maximum fun including and excluding the current node
        include += child_exclude
        exclude += max(child_include, child_exclude)
    
    # Return maximum fun including and excluding the current node
    return include, exclude

def main():
    """Read input and calculate maximum total fun."""
    # Read the number of employees
    n = int(sys.stdin.readline())
    
    # Read the fun values for each employee
    fun = [0] + list(map(int, sys.stdin.readline().split()))
    
    # Initialize the graph as an adjacency list
    graph = [[] for _ in range(n + 1)]
    
    # Read the manager pairs and build the graph
    for _ in range(n - 1):
        u, v = map(int, sys.stdin.readline().split())
        graph[u].append(v)
        graph[v].append(u)
    
    # Perform DFS traversal from an arbitrary node (in this case, node 1)
    include, exclude = dfs(1, 0, graph, fun)
    
    # Print the maximum total fun
    print(max(include, exclude))

if __name__ == "__main__":
    main()
```