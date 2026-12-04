To solve the problem of determining which child remains at the end in the game of Musical Chairs, we can utilize a well-known algorithm related to the Josephus problem. The specific case we are dealing with involves skipping one child and sending the next one home, which can be modeled mathematically.

### Explanation of the Approach

1. **Understanding the Problem**: We have `n` children arranged in a circle. The teacher starts at the first child, skips one, and sends the next child home. This process continues until only one child remains.

2. **Josephus Problem**: This problem can be solved using the Josephus function, which is defined recursively:
   - For `n = 1`, the position of the last child is `0` (0-indexed).
   - For `n > 1`, the position can be calculated as:
     \[
     J(n) = (J(n-1) + 2) \mod n
     \]
   Here, `2` represents the fact that we skip one child (the next child is effectively the second child).

3. **Final Adjustment**: Since the problem requires a 1-indexed output (children are numbered from 1 to n), we need to convert the final result from 0-indexed to 1-indexed by adding 1.

### Implementation

We can implement this in Python efficiently using an iterative approach to avoid deep recursion, especially since `n` can be as large as \(10^6\).

Here is the complete Python program:

```python
def last_child_standing(n):
    last_position = 0  # Josephus position for 1 child is 0 (0-indexed)
    for i in range(2, n + 1):
        last_position = (last_position + 2) % i
    return last_position + 1  # Convert to 1-indexed

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_child_standing(n))
```

### How to Use the Program

1. The program reads an integer `n` from standard input, which represents the number of children.
2. It computes the last child standing using the `last_child_standing` function.
3. Finally, it prints the result.

### Complexity

The time complexity of this solution is \(O(n)\), which is efficient given the constraints. The space complexity is \(O(1)\) since we are using a constant amount of space regardless of the input size. 

This approach ensures that we can handle the maximum constraint of \(n = 10^6\) comfortably within the limits of typical execution time.