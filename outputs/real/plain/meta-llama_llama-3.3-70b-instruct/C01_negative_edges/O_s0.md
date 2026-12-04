```python
import sys
import heapq

def main():
    n, m = map(int, sys.stdin.readline().split())
    graph = [[] for _ in range(n + 1)]

    for _ in range(m):
        u, v, w = map(int, sys.stdin.readline().split())
        graph[u].append((v, w))

    distances = [float('inf')] * (n + 1)
    distances[1] = 0
    pq = [(0, 1)]

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    if distances[n] == float('inf'):
        print(-1)
    else:
        print(distances[n])

if __name__ == "__main__":
    main()
```