```python
import sys
import heapq

def dijkstra(n, edges):
    """
    Dijkstra's algorithm to find the shortest path from node 1 to node n.
    
    Args:
    n (int): The number of nodes.
    edges (list): A list of edges, where each edge is a tuple (u, v, w) representing a directed edge from node u to node v with weight w.
    
    Returns:
    int: The minimum total weight from node 1 to node n, or -1 if node n cannot be reached.
    """
    # Create an adjacency list representation of the graph
    graph = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        graph[u].append((v, w))

    # Initialize the distance array with infinity for all nodes except node 1
    distance = [float('inf')] * (n + 1)
    distance[1] = 0

    # Create a priority queue to store nodes to be processed
    pq = [(0, 1)]

    while pq:
        # Extract the node with the minimum distance from the priority queue
        curr_dist, curr_node = heapq.heappop(pq)

        # If the current node is node n, return the distance
        if curr_node == n:
            return curr_dist

        # If the current distance is greater than the already known distance, skip this node
        if curr_dist > distance[curr_node]:
            continue

        # Iterate over all neighbors of the current node
        for neighbor, weight in graph[curr_node]:
            # Calculate the distance to the neighbor through the current node
            new_dist = curr_dist + weight

            # If this distance is less than the already known distance, update the distance and push the neighbor into the priority queue
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    # If node n cannot be reached, return -1
    return -1

def main():
    # Read the input
    n, m = map(int, sys.stdin.readline().split())
    edges = [tuple(map(int, sys.stdin.readline().split())) for _ in range(m)]

    # Solve the problem
    result = dijkstra(n, edges)

    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```