To solve the problem of counting friend circles among students based on their friendships, we can model the situation as an undirected graph where each student is a node and each friendship is an edge connecting two nodes. The goal is to find the number of connected components in this graph, where each connected component represents a friend circle.

We can use Depth-First Search (DFS) or Breadth-First Search (BFS) to explore the graph and count the number of connected components. Here’s how we can implement this in Python:

```python
def find_friend_circles(n, friendships):
    from collections import defaultdict, deque

    # Create an adjacency list for the graph
    graph = defaultdict(list)
    
    # Build the graph from the friendships
    for u, v in friendships:
        graph[u].append(v)
        graph[v].append(u)

    visited = [False] * (n + 1)  # Track visited students
    circles_count = 0

    def bfs(start):
        queue = deque([start])
        visited[start] = True
        while queue:
            student = queue.popleft()
            for friend in graph[student]:
                if not visited[friend]:
                    visited[friend] = True
                    queue.append(friend)

    # Iterate through each student
    for student in range(1, n + 1):
        if not visited[student]:  # Found a new friend circle
            bfs(student)
            circles_count += 1

    return circles_count

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

# First line contains n and m
n, m = map(int, data[0].split())
friendships = [tuple(map(int, line.split())) for line in data[1:m + 1]]

# Get the number of friend circles
result = find_friend_circles(n, friendships)

# Print the result
print(result)
```

### Explanation of the Code:

1. **Graph Representation**: We use a dictionary of lists (`defaultdict`) to represent the adjacency list of the graph. Each student points to a list of their friends.

2. **Input Handling**: We read all input at once and parse the number of students (`n`) and friendships (`m`). We then construct the list of friendships.

3. **BFS Function**: The `bfs` function explores all students connected to a given starting student. It marks each visited student to avoid counting them multiple times.

4. **Counting Circles**: We iterate through each student. If a student hasn't been visited, it indicates a new friend circle, and we initiate a BFS from that student, incrementing our friend circle count.

5. **Output**: Finally, we print the total number of friend circles.

This approach efficiently handles the constraints provided, ensuring that we can process up to 200,000 students and friendships within a reasonable time frame.