To solve this problem, we need to determine the number of friend circles in a school where each friend circle is defined as the largest set of students where any two students are connected through a chain of friendships. This problem can be modeled as finding the number of connected components in an undirected graph, where each student is a node and each friendship is an edge between two nodes.

### Approach
1. **Graph Representation**: Represent the friendships as an undirected graph using an adjacency list. Each node (student) will have a list of its neighbors (friends).
2. **Visited Tracking**: Use a boolean array to keep track of which nodes have been visited during the traversal.
3. **Depth-First Search (DFS)**: For each unvisited node, initiate a DFS to explore all reachable nodes. Each initiation of DFS corresponds to a new friend circle (connected component).
4. **Count Components**: The number of times DFS is initiated gives the number of connected components, which is the answer.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    graph = [[] for _ in range(n+1)]
    
    idx = 2
    for _ in range(m):
        u = int(data[idx])
        v = int(data[idx+1])
        idx += 2
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * (n+1)
    count = 0
    for i in range(1, n+1):
        if not visited[i]:
            count += 1
            stack = [i]
            visited[i] = True
            while stack:
                node = stack.pop()
                for neighbor in graph[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints. The first two values are the number of students (n) and friendships (m).
2. **Graph Construction**: An adjacency list `graph` is built where each index represents a student, and the list at each index contains the student's friends.
3. **DFS Traversal**: For each student, if they haven't been visited, a DFS is initiated. The DFS uses a stack to explore all reachable students (friends) from the current student, marking them as visited.
4. **Counting Components**: Each time a new DFS is started, it signifies a new friend circle (connected component). The count of these initiations is the answer, printed at the end.

This approach efficiently counts the connected components in an undirected graph using DFS, which is optimal for the given constraints. The time complexity is O(n + m) as each node and edge is processed once, and the space complexity is O(n + m) to store the graph and visited array.