```python
import sys

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def main():
    n = read_int()
    w = list(read_ints())
    graph = [[] for _ in range(n)]
    for _ in range(n):
        u, v = read_ints()
        graph[u-1].append(v-1)
        graph[v-1].append(u-1)

    max_population = 0
    for mask in range(1 << n):
        valid = True
        population = 0
        for i in range(n):
            if (mask & (1 << i)) > 0:
                population += w[i]
                for j in graph[i]:
                    if (mask & (1 << j)) > 0:
                        valid = False
                        break
                if not valid:
                    break
        if valid:
            max_population = max(max_population, population)

    print(max_population)

if __name__ == "__main__":
    main()
```

This solution tries all possible subsets of villages and checks if it's valid to build towers in all villages in the subset. If it's valid, it calculates the total population of the subset and updates the maximum population if necessary. The time complexity of this solution is O(2^n * n), which is not efficient for large inputs. 

However, this problem can be solved more efficiently using a graph coloring approach. The idea is to color the graph with two colors such that no two adjacent vertices have the same color. Then, we can build towers in all villages with one color. This approach has a time complexity of O(n + m), where n is the number of villages and m is the number of roads. 

Here is the more efficient solution:

```python
import sys

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def main():
    n = read_int()
    w = list(read_ints())
    graph = [[] for _ in range(n)]
    for _ in range(n):
        u, v = read_ints()
        graph[u-1].append(v-1)
        graph[v-1].append(u-1)

    color = [-1] * n
    for i in range(n):
        if color[i] == -1:
            color[i] = 0
            stack = [i]
            while stack:
                u = stack.pop()
                for v in graph[u]:
                    if color[v] == -1:
                        color[v] = 1 - color[u]
                        stack.append(v)
                    elif color[v] == color[u]:
                        print(0)
                        return

    max_population = 0
    for c in range(2):
        population = sum(w[i] for i in range(n) if color[i] == c)
        max_population = max(max_population, population)

    print(max_population)

if __name__ == "__main__":
    main()
```

This solution first colors the graph using a depth-first search. Then, it calculates the total population of villages with each color and prints the maximum population.