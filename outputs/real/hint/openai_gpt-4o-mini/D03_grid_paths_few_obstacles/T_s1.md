To solve the problem of counting the number of distinct paths from the top-left corner to the bottom-right corner of a grid with blocked cells, we can utilize dynamic programming combined with combinatorial mathematics. Given the constraints, we need an efficient approach that avoids direct simulation of the grid.

Here's a complete Python program that implements this solution:

```python
def factorial(n, mod):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result = (result * i) % mod
    return result

def mod_inverse(a, mod):
    return pow(a, mod - 2, mod)

def binomial_coefficient(n, k, mod):
    if k > n or k < 0:
        return 0
    numerator = factorial(n, mod)
    denominator = (factorial(k, mod) * factorial(n - k, mod)) % mod
    return (numerator * mod_inverse(denominator, mod)) % mod

def count_paths(h, w, blocked):
    mod = 10**9 + 7
    
    # Sort blocked cells
    blocked.sort()
    
    # Initialize the number of paths to the destination without any blocks
    total_paths = binomial_coefficient(h + w - 2, h - 1, mod)
    
    # To store the number of paths to each blocked cell
    paths_to_blocked = []
    
    for r, c in blocked:
        # Calculate paths to (r, c)
        paths_to_rc = binomial_coefficient(r + c - 2, r - 1, mod)
        for br, bc in blocked:
            if (br < r) or (br == r and bc < c):
                # Subtract paths that go through previously considered blocked cells
                paths_to_rc -= (paths_to_blocked[-1] * binomial_coefficient((r - br) + (c - bc), r - br, mod)) % mod
                paths_to_rc %= mod
        
        paths_to_blocked.append(paths_to_rc)
    
    # Subtract paths that go through blocked cells from total paths
    for i, (r, c) in enumerate(blocked):
        total_paths -= paths_to_blocked[i]
        total_paths %= mod
    
    return total_paths

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w, k = map(int, data[0].split())
    blocked = [tuple(map(int, line.split())) for line in data[1:k + 1]]
    
    result = count_paths(h, w, blocked)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Factorial and Inverse Functions**: We define functions to compute factorials and their modular inverses using Fermat's Little Theorem, which allows us to compute binomial coefficients efficiently.

2. **Binomial Coefficient**: This function calculates the number of ways to choose `k` items from `n` items, which is essential for counting paths in the grid.

3. **Count Paths Function**: This function calculates the total number of paths from the start to the end cell while accounting for blocked cells:
   - First, it calculates the total paths without any blocks.
   - Then, for each blocked cell, it calculates the paths leading to that cell and subtracts paths that go through any previously considered blocked cells.

4. **Main Function**: This function reads input, processes it, and calls the `count_paths` function to get the result, which is then printed.

### Complexity:
- The algorithm is efficient due to the limited number of blocked cells (at most 2000), allowing us to compute paths using combinatorial mathematics rather than simulating the entire grid. The overall complexity is manageable within the constraints provided.