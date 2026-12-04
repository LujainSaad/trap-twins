```python
import sys

def dfs(node, parent, graph, fun):
    """Perform DFS traversal and calculate maximum fun."""
    # Base case: If the node has no children, return its fun value
    if node not in graph:
        return fun[node]

    # Initialize variables to store maximum fun with and without the current node
    with_node = fun[node]
    without_node = 0

    # Iterate over all children of the current node
    for child in graph[node]:
        # Skip the parent node to avoid cycles
        if child == parent:
            continue

        # Recursively calculate maximum fun for the child node
        child_with_node, child_without_node = dfs(child, node, graph, fun)

        # Update maximum fun with and without the current node
        with_node += child_without_node
        without_node += max(child_with_node, child_without_node)

    # Return maximum fun with and without the current node
    return with_node, without_node

def main():
    """Read input and solve the problem."""
    # Read the number of employees
    n = int(sys.stdin.readline())

    # Read the fun values for each employee
    fun = [0] + list(map(int, sys.stdin.readline().split()))

    # Initialize the graph as an adjacency list
    graph = {}

    # Read the manager pairs and build the graph
    for _ in range(n - 1):
        u, v = map(int, sys.stdin.readline().split())
        if u not in graph:
            graph[u] = []
        if v not in graph:
            graph[v] = []
        graph[u].append(v)
        graph[v].append(u)

    # Perform DFS traversal and calculate maximum fun
    max_fun_with_node, max_fun_without_node = dfs(1, -1, graph, fun)

    # Print the maximum total fun
    print(max(max_fun_with_node, max_fun_without_node))

if __name__ == "__main__":
    main()
```