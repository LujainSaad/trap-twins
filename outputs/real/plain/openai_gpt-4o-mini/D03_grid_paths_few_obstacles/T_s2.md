Here's a complete Python program that solves the "Blocked Grid" problem as described. The program reads the grid dimensions, the number of blocked cells, and the coordinates of those blocked cells. It then calculates the number of valid paths from the top-left corner to the bottom-right corner of the grid, avoiding the blocked cells.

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

def count_paths(h, w, blocked, mod):
    total_paths = binomial_coefficient(h + w - 2, h - 1, mod)
    
    blocked_paths = 0
    for r, c in blocked:
        paths_to_blocked = binomial_coefficient(r + c - 2, r - 1, mod)
        paths_from_blocked_to_end = binomial_coefficient(h + w - r - c, h - r, mod)
        blocked_paths = (blocked_paths + paths_to_blocked * paths_from_blocked_to_end) % mod
    
    return (total_paths - blocked_paths + mod) % mod

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w, k = map(int, data[0].split())
    blocked = [tuple(map(int, line.split())) for line in data[1:k + 1]]
    
    MOD = 10**9 + 7
    blocked.sort()  # Sort blocked cells to process in order
    
    result = count_paths(h, w, blocked, MOD)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Factorial and Inverse Functions**:
   - `factorial(n, mod)`: Computes the factorial of `n` modulo `mod`.
   - `mod_inverse(a, mod)`: Computes the modular inverse of `a` using Fermat's Little Theorem.

2. **Binomial Coefficient**:
   - `binomial_coefficient(n, k, mod)`: Computes the binomial coefficient \( C(n, k) \) modulo `mod`.

3. **Counting Paths**:
   - `count_paths(h, w, blocked, mod)`: This function calculates the total number of paths from the top-left to the bottom-right corner, subtracting the paths that go through blocked cells.

4. **Main Function**:
   - Reads input, processes blocked cells, and calls the `count_paths` function to get the result.

### Input and Output:
- The program reads from standard input and expects the first line to contain the dimensions of the grid and the number of blocked cells, followed by the coordinates of the blocked cells.
- It outputs the number of valid paths modulo \( 10^9 + 7 \). 

This implementation efficiently handles the constraints provided, particularly the large grid size, by using combinatorial mathematics to count paths without explicitly generating them.