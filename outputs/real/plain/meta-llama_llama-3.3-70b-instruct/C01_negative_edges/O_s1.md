```python
import sys
import heapq

def main():
    input = sys.stdin.readline
    n, m = map(int, input().split())
    graph = [[] for _ in range(n + 1)]

    for _ in range(m):
        u, v, w = map(int, input().split())
        graph[u].append((v, w))

    distance = [float('inf')] * (n + 1)
    distance[1] = 0
    queue = [(0, 1)]

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        if current_distance > distance[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            new_distance = current_distance + weight

            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                heapq.heappush(queue, (new_distance, neighbor))

    if distance[n] == float('inf'):
        print(-1)
    else:
        print(distance[n])

if __name__ == "__main__":
    main()
```