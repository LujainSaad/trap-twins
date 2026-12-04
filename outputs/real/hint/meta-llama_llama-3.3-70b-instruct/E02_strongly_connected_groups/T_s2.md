```python
from collections import defaultdict, deque

def count_groups(n, edges):
    # Build the graph
    graph = defaultdict(list)
    reverse_graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        reverse_graph[v].append(u)

    # Initialize the visited set
    visited = set()

    # Initialize the group count
    group_count = 0

    # Iterate over all nodes
    for node in range(1, n + 1):
        # If the node is not visited, perform a BFS
        if node not in visited:
            group_count += 1
            queue = deque([node])
            visited.add(node)

            # Perform a BFS to mark all reachable nodes
            while queue:
                current_node = queue.popleft()
                for neighbor in graph[current_node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
                        visited.add(neighbor)

            # Perform a BFS on the reverse graph to mark all nodes that can reach the current group
            queue = deque([node])
            while queue:
                current_node = queue.popleft()
                for neighbor in reverse_graph[current_node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
                        visited.add(neighbor)

    return group_count

# Read the input
n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]

# Count the groups
group_count = count_groups(n, edges)

# Print the result
print(group_count)
```