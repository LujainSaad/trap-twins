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
        is_valid = True
        for neighbor in graph[i]:
            if w[neighbor] >= w[i]:
                is_valid = False
                break
        if is_valid:
            max_weight = max(max_weight, w[i])

    print(max_weight)

if __name__ == "__main__":
    main()
```