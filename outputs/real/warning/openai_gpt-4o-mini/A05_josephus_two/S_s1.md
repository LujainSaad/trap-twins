To solve the problem of determining which child remains until the end in the game of musical chairs, we can utilize a well-known algorithm related to the Josephus problem. The specific case we are dealing with is where every second child is eliminated in a circular manner.

Here's a step-by-step breakdown of the approach:

1. **Understanding the Problem**: We have `n` children sitting in a circle. Starting from the first child, we skip one child and eliminate the next one. This process continues until only one child remains.

2. **Josephus Problem**: The problem can be modeled using the Josephus problem formula. For every elimination step where every second person is removed, the position of the last remaining person can be calculated using a recursive relation:
   - `Josephus(n) = (Josephus(n-1) + 2) % n` for `n > 1`
   - `Josephus(1) = 0` (base case, where the last person standing is the first person in a 0-indexed system)

3. **Conversion to 1-indexed**: Since the problem requires a 1-indexed output (children are numbered from 1 to n), we will add 1 to the final result.

4. **Iterative Approach**: Instead of using recursion, we can compute the result iteratively to avoid stack overflow issues for large `n`.

Here is the complete Python program that implements this logic:

```python
def last_child_standing(n):
    last_position = 0  # Josephus(1) is 0 in 0-indexed
    for i in range(2, n + 1):
        last_position = (last_position + 2) % i
    return last_position + 1  # Convert to 1-indexed

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_child_standing(n))
```

### Explanation of the Code:
- The function `last_child_standing(n)` computes the position of the last child remaining using an iterative approach.
- We start with the base case where the last position is `0` for one child.
- We then iterate from `2` to `n`, updating the last position using the formula derived from the Josephus problem.
- Finally, we convert the result to a 1-indexed format by adding `1` before returning it.
- The main block reads the input, calls the function, and prints the result.

### Complexity:
- The time complexity of this solution is O(n), which is efficient enough given the constraints (up to 1,000,000). The space complexity is O(1) since we only use a few variables for calculations.