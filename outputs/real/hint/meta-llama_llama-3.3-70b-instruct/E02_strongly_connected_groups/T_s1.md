```python
from collections import defaultdict, deque

def find_groups(n, edges):
    # Build the graph
    graph = defaultdict(list)
    reverse_graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        reverse_graph[v].append(u)

    # Initialize visited sets
    visited = set()
    reverse_visited = set()

    # Initialize group count
    group_count = 0

    # Iterate over all nodes
    for node in range(1, n + 1):
        # If the node is not visited, perform a BFS
        if node not in visited:
            # Perform a BFS from the current node
            queue = deque([node])
            visited.add(node)
            component = {node}

            while queue:
                current_node = queue.popleft()
                for neighbor in graph[current_node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
                        visited.add(neighbor)
                        component.add(neighbor)

            # Perform a BFS from each node in the component in the reverse graph
            for node in component:
                if node not in reverse_visited:
                    queue = deque([node])
                    reverse_visited.add(node)

                    while queue:
                        current_node = queue.popleft()
                        for neighbor in reverse_graph[current_node]:
                            if neighbor not in reverse_visited:
                                queue.append(neighbor)
                                reverse_visited.add(neighbor)

            # If all nodes in the component are reachable from each other in both directions, increment the group count
            if len(component) == len([node for node in component if node in reverse_visited]):
                group_count += 1

    return group_count

# Read input
n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]

# Find and print the number of groups
print(find_groups(n, edges))
```