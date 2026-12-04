```python
import sys

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def dfs(graph, fun, node, parent):
    """
    Perform DFS traversal and calculate the maximum fun for each node.
    
    Args:
    graph (list): Adjacency list representation of the graph.
    fun (list): List of fun values for each node.
    node (int): Current node.
    parent (int): Parent node.
    
    Returns:
    tuple: Maximum fun including and excluding the current node.
    """
    # Initialize maximum fun including and excluding the current node
    include = fun[node - 1]
    exclude = 0
    
    # Iterate over all children of the current node
    for child in graph[node]:
        # Skip the parent node
        if child == parent:
            continue
        
        # Recursively calculate the maximum fun for the child node
        child_include, child_exclude = dfs(graph, fun, child, node)
        
        # Update the maximum fun including and excluding the current node
        include += child_exclude
        exclude += max(child_include, child_exclude)
    
    # Return the maximum fun including and excluding the current node
    return include, exclude

def main():
    # Read the number of nodes
    n = read_int()
    
    # Read the fun values for each node
    fun = list(read_ints())
    
    # Initialize the adjacency list representation of the graph
    graph = [[] for _ in range(n + 1)]
    
    # Read the edges and build the graph
    for _ in range(n - 1):
        u, v = read_ints()
        graph[u].append(v)
        graph[v].append(u)
    
    # Perform DFS traversal and calculate the maximum fun
    include, exclude = dfs(graph, fun, 1, -1)
    
    # Print the maximum fun
    print(max(include, exclude))

if __name__ == "__main__":
    main()
```