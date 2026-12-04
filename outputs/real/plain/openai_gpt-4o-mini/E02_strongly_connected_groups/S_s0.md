To solve the problem of counting friend circles among students based on given friendships, we can model the problem using graph theory. Each student represents a node, and each friendship represents an undirected edge between two nodes. The goal is to find the number of connected components in this graph.

We can use Depth-First Search (DFS) or Breadth-First Search (BFS) to explore the graph and count the connected components. Here’s how we can implement this in Python:

```python
def main():
    import sys
    from collections import defaultdict, deque

    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n (number of students) and m (number of friendships)
    n, m = map(int, data[0].split())
    
    # Create an adjacency list for the graph
    graph = defaultdict(list)
    
    # Read the friendships and populate the graph
    for i in range(1, m + 1):
        u, v = map(int, data[i].split())
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * (n + 1)  # Track visited students
    friend_circles = 0  # Count of friend circles

    # Function to perform DFS
    def dfs(student):
        stack = [student]
        while stack:
            current = stack.pop()
            for neighbor in graph[current]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)

    # Iterate through each student
    for student in range(1, n + 1):
        if not visited[student]:
            # Found a new friend circle
            visited[student] = True
            friend_circles += 1
            # Perform DFS to mark all connected students
            dfs(student)

    # Output the number of friend circles
    print(friend_circles)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: We read all input at once and split it into lines. The first line contains `n` (number of students) and `m` (number of friendships). The subsequent lines contain pairs of integers representing friendships.

2. **Graph Representation**: We use a dictionary of lists (`defaultdict`) to represent the adjacency list of the graph. Each student points to a list of their friends.

3. **Visited Tracking**: We maintain a list `visited` to keep track of which students have already been accounted for in a friend circle.

4. **DFS Implementation**: We define a `dfs` function that uses a stack to explore all connected nodes (friends) starting from a given student.

5. **Counting Friend Circles**: We iterate through each student. If a student hasn't been visited, it indicates the start of a new friend circle. We then call `dfs` to mark all students in that circle as visited.

6. **Output**: Finally, we print the total number of friend circles found.

This solution efficiently handles the constraints provided, ensuring that we can process up to 200,000 students and friendships within a reasonable time frame.