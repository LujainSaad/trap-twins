```python
import sys
import heapq

def dijkstra(n, roads):
    graph = [[] for _ in range(n + 1)]
    for u, v, w in roads:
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

    return distances[n] if distances[n] != float('inf') else -1

def main():
    input = sys.stdin.readline
    n, m = map(int, input().split())
    roads = [tuple(map(int, input().split())) for _ in range(m)]
    result = dijkstra(n, roads)
    print(result)

if __name__ == "__main__":
    main()
```