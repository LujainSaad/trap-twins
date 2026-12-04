```python
import sys

MOD = 10**9 + 7
MAXN = 10**5 + 5

# Precompute factorials and inverse factorials
factorials = [1] * MAXN
inverse_factorials = [1] * MAXN
for i in range(1, MAXN):
    factorials[i] = (factorials[i-1] * i) % MOD
inverse_factorials[-1] = pow(factorials[-1], MOD-2, MOD)
for i in range(MAXN-2, 0, -1):
    inverse_factorials[i] = (inverse_factorials[i+1] * (i+1)) % MOD

def choose(n, k):
    """Compute the binomial coefficient n choose k."""
    return (factorials[n] * inverse_factorials[k] * inverse_factorials[n-k]) % MOD

def main():
    h, w, k = map(int, sys.stdin.readline().split())
    blocked = set()
    for _ in range(k):
        r, c = map(int, sys.stdin.readline().split())
        blocked.add((r, c))

    # Create a list of all cells, including the start and end cells
    cells = [(1, 1)]
    for r, c in blocked:
        cells.append((r, c))
    cells.append((h, w))
    cells.sort()

    # Initialize a dictionary to store the number of paths to each cell
    paths = {(1, 1): 1}

    # Iterate over all cells
    for i, (r, c) in enumerate(cells):
        # If this cell is blocked, skip it
        if (r, c) in blocked:
            continue

        # Compute the number of paths to this cell
        for j in range(i):
            prev_r, prev_c = cells[j]
            if prev_r == r and prev_c < c:
                paths[(r, c)] = (paths.get((r, c), 0) + paths.get((prev_r, prev_c), 0)) % MOD
            elif prev_r < r and prev_c == c:
                paths[(r, c)] = (paths.get((r, c), 0) + paths.get((prev_r, prev_c), 0)) % MOD

    # Print the number of paths to the end cell
    print(paths.get((h, w), 0))

if __name__ == "__main__":
    main()
```