```python
import sys
import heapq

def read_input():
    h, w = map(int, sys.stdin.readline().split())
    g = [list(map(int, sys.stdin.readline().split())) for _ in range(h)]
    return h, w, g

def min_cost(h, w, g):
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    queue = [(g[0][0], 0, 0)]
    visited = {(0, 0): g[0][0]}
    
    while queue:
        cost, r, c = heapq.heappop(queue)
        
        if r == h - 1 and c == w - 1:
            return cost
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < h and 0 <= nc < w:
                new_cost = cost + g[nr][nc]
                
                if (nr, nc) not in visited or new_cost < visited[(nr, nc)]:
                    visited[(nr, nc)] = new_cost
                    heapq.heappush(queue, (new_cost, nr, nc))

def main():
    h, w, g = read_input()
    min_cost_value = min_cost(h, w, g)
    print(min_cost_value)

if __name__ == "__main__":
    main()
```