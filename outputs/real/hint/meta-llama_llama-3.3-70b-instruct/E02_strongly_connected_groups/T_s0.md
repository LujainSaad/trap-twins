```python
from collections import defaultdict, deque

def count_groups(n, edges):
    """
    Count the number of groups in a directed graph where two cities belong to the same group if you can travel from each one to the other.

    Args:
    n (int): The number of cities.
    edges (list): A list of directed edges where each edge is represented as a tuple (u, v).

    Returns:
    int: The number of groups.
    """
    # Create an adjacency list representation of the graph
    graph = defaultdict(list)
    reverse_graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        reverse_graph[v].append(u)

    # Initialize a visited set to keep track of visited cities
    visited = set()

    # Initialize a variable to count the number of groups
    count = 0

    # Iterate over all cities
    for city in range(1, n + 1):
        # If the city is not visited, perform a BFS traversal
        if city not in visited:
            # Initialize a queue with the current city
            queue = deque([city])
            visited.add(city)

            # Initialize a set to store the cities in the current group
            group = {city}

            # Perform a BFS traversal
            while queue:
                current_city = queue.popleft()

                # Add all unvisited neighbors to the queue and mark them as visited
                for neighbor in graph[current_city]:
                    if neighbor not in visited:
                        queue.append(neighbor)
                        visited.add(neighbor)
                        group.add(neighbor)

                # Add all unvisited reverse neighbors to the queue and mark them as visited
                for reverse_neighbor in reverse_graph[current_city]:
                    if reverse_neighbor not in visited:
                        queue.append(reverse_neighbor)
                        visited.add(reverse_neighbor)
                        group.add(reverse_neighbor)

            # Increment the count of groups
            count += 1

    return count

# Read the input
n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]

# Count the number of groups
groups = count_groups(n, edges)

# Print the result
print(groups)
```