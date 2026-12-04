To solve the problem of finding the last person standing in a circle after repeatedly eliminating every second person, we can utilize a well-known mathematical approach rather than simulating the entire elimination process, which would be inefficient for large values of `n`.

The problem can be related to the Josephus problem, specifically the case where every second person is eliminated. The solution can be derived using a recursive formula or an iterative approach.

Here's a concise explanation of the iterative approach:
1. We start with `n` people.
2. We can represent the position of the last person standing using a zero-based index.
3. The position can be calculated iteratively using the formula:
   - For `k = 2` (every second person), the position can be computed as:
     - `josephus(n) = (josephus(n - 1) + 2) % n` with the base case `josephus(1) = 0`.
4. Finally, since the problem requires a one-based index, we add 1 to the result.

Here is the complete Python program that implements this logic:

```python
def last_one_standing(n):
    last_position = 0  # josephus(1) = 0 in zero-based index
    for i in range(2, n + 1):
        last_position = (last_position + 2) % i
    return last_position + 1  # Convert to one-based index

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
- The function `last_one_standing(n)` calculates the last person's position using an iterative approach.
- We start with `last_position` initialized to 0 (the position of the last person standing when there's only one person).
- We loop from 2 to `n`, updating the `last_position` using the formula derived from the Josephus problem.
- Finally, we return the position adjusted to a one-based index by adding 1.
- The main block reads the input, calls the function, and prints the result.

### Complexity:
- The time complexity of this solution is O(n), which is efficient enough given the constraints (up to 1,000,000). The space complexity is O(1) since we are using a constant amount of space.