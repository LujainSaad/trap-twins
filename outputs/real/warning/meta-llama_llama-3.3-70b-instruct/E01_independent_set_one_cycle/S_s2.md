```python
import sys

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def dfs(graph, fun, node, parent):
    """
    Perform DFS traversal from the given node.

    Args:
    graph (list): Adjacency list representation of the graph.
    fun (list): List of fun values for each node.
    node (int): Current node.
    parent (int): Parent node.

    Returns:
    tuple: Maximum fun with and without the current node.
    """
    # Initialize maximum fun with and without the current node
    with_node = fun[node]
    without_node = 0

    # Iterate over all neighbors of the current node
    for neighbor in graph[node]:
        # Skip the parent node
        if neighbor == parent:
            continue

        # Recursively calculate the maximum fun for the neighbor
        neighbor_with, neighbor_without = dfs(graph, fun, neighbor, node)

        # Update the maximum fun with and without the current node
        with_node += neighbor_without
        without_node += max(neighbor_with, neighbor_without)

    return with_node, without_node

def main():
    # Read the number of nodes
    n = read_int()

    # Read the fun values for each node
    fun = list(read_ints())

    # Initialize the adjacency list representation of the graph
    graph = [[] for _ in range(n)]

    # Read the edges and build the graph
    for _ in range(n - 1):
        u, v = read_ints()
        u -= 1
        v -= 1
        graph[u].append(v)
        graph[v].append(u)

    # Perform DFS traversal from an arbitrary node (in this case, node 0)
    with_node, without_node = dfs(graph, fun, 0, -1)

    # Print the maximum total fun
    print(max(with_node, without_node))

if __name__ == "__main__":
    main()
```