```python
import sys

def read_ints():
    return list(map(int, sys.stdin.readline().split()))

def main():
    n = int(sys.stdin.readline())
    w = read_ints()
    graph = [[] for _ in range(n)]
    for _ in range(n):
        u, v = read_ints()
        graph[u-1].append(v-1)
        graph[v-1].append(u-1)

    max_weight = 0
    for i in range(n):
        neighbor_weights = [w[j] for j in graph[i]]
        neighbor_weights.sort(reverse=True)
        max_weight = max(max_weight, w[i] + sum(neighbor_weights[1::2]))

    print(max_weight)

if __name__ == "__main__":
    main()
```