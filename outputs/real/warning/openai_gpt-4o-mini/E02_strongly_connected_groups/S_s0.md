To solve the problem of counting the number of friend circles among students based on their friendships, we can model the problem using graph theory. Each student can be represented as a node, and each friendship as an undirected edge between two nodes. The task is to find the number of connected components in this graph, where each connected component represents a friend circle.

We can use Depth-First Search (DFS) or Breadth-First Search (BFS) to explore the graph and count the number of connected components. Given the constraints (up to 200,000 students and friendships), we need an efficient approach that can handle large inputs.

Here is the complete Python program that implements this solution:

```python
def find_friend_circles(n, friendships):
    from collections import defaultdict, deque

    # Create an adjacency list for the graph
    graph = defaultdict(list)
    
    # Build the graph from the friendships
    for u, v in friendships:
        graph[u].append(v)
        graph[v].append(u)

    visited = [False] * (n + 1)  # To track visited students
    friend_circle_count = 0

    # Function to perform BFS
    def bfs(start):
        queue = deque([start])
        visited[start] = True
        while queue:
            student = queue.popleft()
            for friend in graph[student]:
                if not visited[friend]:
                    visited[friend] = True
                    queue.append(friend)

    # Iterate through all students
    for student in range(1, n + 1):
        if not visited[student]:  # If the student hasn't been visited, it's a new circle
            bfs(student)  # Explore the entire friend circle
            friend_circle_count += 1  # Increment the count of friend circles

    return friend_circle_count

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
1. **Graph Representation**: We use a dictionary of lists to represent the adjacency list of the graph.
2. **Input Handling**: We read all input at once and parse it. The first line gives us the number of students `n` and the number of friendships `m`. The subsequent lines provide the friendships.
3. **BFS Function**: We define a BFS function to explore all friends connected to a given student. This function marks all reachable students as visited.
4. **Counting Circles**: We iterate through each student. If a student hasn't been visited, we call the BFS function starting from that student, indicating we've found a new friend circle and increment our count.
5. **Output**: Finally, we print the total number of friend circles found.

This approach efficiently counts the number of connected components in the graph, which corresponds to the number of friend circles.