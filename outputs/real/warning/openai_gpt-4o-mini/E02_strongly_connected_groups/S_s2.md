To solve the problem of counting the number of friend circles in a school based on given friendships, we can model the problem using graph theory. Each student can be represented as a node, and each friendship as an undirected edge between two nodes. The task is to find the number of connected components in this undirected graph.

We can use Depth-First Search (DFS) or Breadth-First Search (BFS) to explore the graph and count the connected components. Here’s a step-by-step breakdown of the approach:

1. **Input Reading**: Read the number of students (n) and the number of friendships (m). Then read the pairs of friendships.
2. **Graph Representation**: Use an adjacency list to represent the graph.
3. **DFS/BFS Implementation**: Implement a DFS or BFS function to explore all nodes in a connected component starting from any unvisited node.
4. **Count Connected Components**: Iterate through all students, and for each unvisited student, initiate a DFS/BFS, marking all reachable students as visited. Each initiation represents a new friend circle.
5. **Output the Result**: Finally, print the count of friend circles.

Here is the complete Python program implementing the above logic:

```python
def main():
    import sys
    from collections import defaultdict, deque

    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Create an adjacency list for the graph
    graph = defaultdict(list)
    
    # Read the friendships
    for i in range(1, m + 1):
        u, v = map(int, data[i].split())
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * (n + 1)  # To track visited students
    friend_circles = 0
    
    # Function to perform DFS
    def dfs(node):
        stack = [node]
        while stack:
            current = stack.pop()
            for neighbor in graph[current]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)

    # Count the number of connected components
    for student in range(1, n + 1):
        if not visited[student]:
            visited[student] = True
            dfs(student)
            friend_circles += 1
    
    # Output the number of friend circles
    print(friend_circles)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **Graph Construction**: We use a `defaultdict` to create an adjacency list where each student points to a list of their friends.
- **DFS Function**: The `dfs` function uses a stack to explore all connected nodes starting from the given node. It marks nodes as visited to avoid counting them multiple times.
- **Counting Circles**: We loop through each student, and if they haven't been visited, we start a new DFS from that student, indicating a new friend circle.
- **Output**: Finally, we print the total number of friend circles.

### Complexity:
- **Time Complexity**: O(n + m), where n is the number of students and m is the number of friendships. This is efficient given the constraints.
- **Space Complexity**: O(n + m) for storing the graph and the visited list.

This solution efficiently counts the number of friend circles based on the provided friendships.