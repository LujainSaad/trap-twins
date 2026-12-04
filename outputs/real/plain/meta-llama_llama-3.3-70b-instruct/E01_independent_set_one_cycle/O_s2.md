```python
import sys

def dfs(node, parent, graph, weights):
    """
    Perform a depth-first search to calculate the maximum population with and without a tower at each node.
    
    Args:
    node (int): The current node.
    parent (int): The parent node.
    graph (list): The adjacency list representation of the graph.
    weights (list): The population of each village.
    
    Returns:
    tuple: A tuple containing the maximum population with a tower at the current node and the maximum population without a tower at the current node.
    """
    # Initialize the maximum population with and without a tower at the current node
    with_tower = weights[node]
    without_tower = 0
    
    # Iterate over all neighbors of the current node
    for neighbor in graph[node]:
        # Skip the parent node to avoid counting it twice
        if neighbor == parent:
            continue
        
        # Recursively calculate the maximum population with and without a tower at the neighbor
        neighbor_with_tower, neighbor_without_tower = dfs(neighbor, node, graph, weights)
        
        # Update the maximum population without a tower at the current node
        without_tower += max(neighbor_with_tower, neighbor_without_tower)
        
        # Update the maximum population with a tower at the current node
        with_tower += neighbor_without_tower
    
    # Return the maximum population with and without a tower at the current node
    return with_tower, without_tower

def main():
    # Read the number of villages
    n = int(sys.stdin.readline())
    
    # Read the population of each village
    weights = list(map(int, sys.stdin.readline().split()))
    
    # Initialize the adjacency list representation of the graph
    graph = [[] for _ in range(n)]
    
    # Read the roads between villages
    for _ in range(n - 1):
        u, v = map(int, sys.stdin.readline().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    
    # Calculate the maximum population with and without a tower at the root node (0)
    with_tower, without_tower = dfs(0, -1, graph, weights)
    
    # Print the maximum total population
    print(max(with_tower, without_tower))

if __name__ == "__main__":
    main()
```