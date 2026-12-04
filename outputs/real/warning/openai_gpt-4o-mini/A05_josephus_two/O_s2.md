To solve the problem of finding the last person standing in a circle where every second person is eliminated, we can utilize a mathematical approach known as the Josephus problem. The Josephus problem has a well-defined recursive relationship, but for our specific case (where every second person is eliminated), we can derive a direct formula.

### Explanation of the Josephus Problem:
1. **Base Case**: If there is only one person (n=1), that person is the last one standing.
2. **Recursive Case**: For more than one person, the position of the last person standing can be derived from the position of the last person standing in a smaller circle. Specifically, if we denote `J(n)` as the position of the last person standing with `n` people, the relationship can be expressed as:
   \[
   J(n) = (J(n-1) + 2) \mod n
   \]
   where `J(1) = 0` (using zero-based indexing).

3. **Final Adjustment**: Since the problem requires a one-based index, we need to convert the final result from zero-based to one-based by adding 1.

### Implementation:
The implementation will involve iterating from 2 to n and applying the recursive relationship iteratively to find the last person standing.

Here's the complete Python program:

```python
def last_one_standing(n):
    # Base case
    last_position = 0  # J(1) = 0 in zero-based index
    
    # Iteratively compute the position for each number of people
    for i in range(2, n + 1):
        last_position = (last_position + 2) % i
    
    # Convert from zero-based index to one-based index
    return last_position + 1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
1. **Function Definition**: We define a function `last_one_standing(n)` that computes the last person standing using the derived formula.
2. **Base Case Initialization**: We start with `last_position = 0`, which corresponds to the last person standing when there is only one person.
3. **Iterative Calculation**: We loop from 2 to n, updating the `last_position` using the formula derived from the Josephus problem.
4. **Output Adjustment**: Finally, we convert the zero-based index to a one-based index by adding 1 before returning the result.
5. **Input Handling**: The program reads from standard input, which is suitable for competitive programming environments.

### Complexity:
The time complexity of this solution is O(n), which is efficient enough given the constraints (1 ≤ n ≤ 10^6). The space complexity is O(1) since we only use a few variables for computation.