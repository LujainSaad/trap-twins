To solve the problem of determining which child remains until the end in the game of musical chairs, we can utilize a well-known algorithm related to the Josephus problem. In this specific case, the problem can be simplified because the teacher skips one child and sends the next one home, which corresponds to a step size of 2 in the Josephus problem.

Here's how we can approach the solution:

1. **Understanding the Josephus Problem**: The Josephus problem can be defined recursively. The position of the last remaining person can be calculated using the formula:
   - For `n = 1`, the position is `0` (0-based index).
   - For `n > 1`, the position can be calculated as:
     \[
     J(n) = (J(n-1) + k) \mod n
     \]
   where `k` is the step size (in our case, `k = 2`).

2. **Iterative Calculation**: Instead of using recursion, we can compute the position iteratively to avoid stack overflow issues for large `n`.

3. **Final Adjustment**: Since the problem requires a 1-based index, we will add `1` to the final result.

Here is the complete Python program that implements this logic:

```python
def last_child_standing(n):
    position = 0  # Josephus position for 1 child is 0 (0-based index)
    
    for i in range(2, n + 1):
        position = (position + 2) % i  # Update position for each number of children
    
    return position + 1  # Convert to 1-based index

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_child_standing(n))
```

### Explanation of the Code:
- The function `last_child_standing(n)` computes the last child's position using an iterative approach.
- We start with the base case where there is only one child.
- For each additional child, we update the position using the formula `(position + 2) % i`.
- Finally, we return the position adjusted to a 1-based index by adding `1`.
- The program reads an integer `n` from standard input and prints the result.

### Complexity:
- The time complexity of this solution is O(n), which is efficient enough given the constraints (up to 1,000,000).
- The space complexity is O(1) since we only use a few variables for computation. 

This solution efficiently determines which child remains last in the game of musical chairs.