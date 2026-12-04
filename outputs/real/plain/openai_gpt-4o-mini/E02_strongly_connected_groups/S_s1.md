To solve the problem of counting the number of friend circles in a school based on the given friendships, we can model the problem using graph theory. Each student can be represented as a node, and each friendship as an undirected edge between two nodes. The goal is to find the number of connected components in this graph.

We can use Depth-First Search (DFS) or Breadth-First Search (BFS) to explore the graph and count the connected components. Below is a complete Python program that implements this approach:

```python
def find_friend_circles(n, friendships):
    from collections import defaultdict, deque
    
    # Create an adjacency list for the graph
    graph = defaultdict(list)
    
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
    
    # Iterate through each student
    for student in range(1, n + 1):
        if not visited[student]:  # If the student hasn't been visited, it's a new circle
            bfs(student)  # Explore the entire circle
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
1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains `n` (number of students) and `m` (number of friendships). The subsequent lines contain pairs of integers representing friendships.

2. **Graph Representation**: We use a dictionary to create an adjacency list that represents the graph. Each student is a key, and the value is a list of friends.

3. **Visited List**: We maintain a list to keep track of which students have been visited during the BFS traversal.

4. **BFS Function**: The `bfs` function explores all friends of a given student, marking them as visited.

5. **Counting Friend Circles**: We iterate through each student. If a student hasn't been visited, we call the BFS function starting from that student, which explores the entire friend circle. We increment the count of friend circles each time we start a new BFS.

6. **Output**: Finally, we print the total number of friend circles.

This solution efficiently handles the constraints provided, ensuring that it works within the limits for `n` and `m` up to 200,000.