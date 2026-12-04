Here's a complete Python program that solves the problem of counting the number of friend circles based on the given friendships. The program uses Depth-First Search (DFS) to explore the connected components in the graph formed by the students and their friendships.

```python
def main():
    import sys
    from collections import defaultdict

    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Create an adjacency list for the graph
    graph = defaultdict(list)
    
    # Read the friendships and build the graph
    for i in range(1, m + 1):
        u, v = map(int, data[i].split())
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * (n + 1)  # To track visited students
    friend_circles = 0
    
    def dfs(student):
        stack = [student]
        while stack:
            current = stack.pop()
            for neighbor in graph[current]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)
    
    # Count the number of connected components (friend circles)
    for student in range(1, n + 1):
        if not visited[student]:
            visited[student] = True
            dfs(student)
            friend_circles += 1
    
    print(friend_circles)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (number of students) and `m` (number of friendships). The subsequent lines contain pairs of integers representing friendships.

2. **Graph Representation**: A dictionary (`defaultdict`) is used to represent the graph, where each student points to a list of their friends.

3. **DFS Function**: A depth-first search (DFS) is implemented to explore all students connected to a given student. It uses a stack to manage the nodes to visit.

4. **Counting Friend Circles**: The main loop iterates through each student. If a student hasn't been visited, it means a new friend circle has been found. The DFS is called for that student, marking all reachable students as visited, and the friend circle count is incremented.

5. **Output**: Finally, the number of friend circles is printed.

### Complexity:
- **Time Complexity**: O(n + m), where `n` is the number of students and `m` is the number of friendships. This is efficient given the constraints.
- **Space Complexity**: O(n + m) for storing the graph and the visited list.

This program efficiently counts the number of friend circles in a school based on the friendships provided.