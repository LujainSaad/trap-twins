To solve the problem of finding the last person standing in a circle after every second person is eliminated, we can utilize a mathematical approach known as the Josephus problem. The Josephus problem has a well-known recursive solution, but we can also derive a non-recursive formula for efficiency, especially given the constraints where \( n \) can be as large as \( 10^6 \).

### Explanation of the Josephus Problem:
1. **Base Case**: If there is only one person, they are the last one standing. Thus, \( J(1) = 1 \).
2. **Recursive Case**: For \( n > 1 \), the position of the last person standing can be determined using the formula:
   \[
   J(n) = (J(n-1) + 2) \mod n
   \]
   This formula accounts for the fact that every second person is eliminated.

3. **Iterative Calculation**: Instead of using recursion, we can compute the last standing position iteratively, which is more efficient and avoids stack overflow for large \( n \).

### Implementation:
The following Python code implements the above logic. It reads an integer \( n \) from standard input and computes the last person standing using an iterative approach.

```python
def last_one_standing(n):
    last_position = 0  # J(1) is 0 in 0-indexed
    for i in range(2, n + 1):
        last_position = (last_position + 2) % i
    return last_position + 1  # Convert to 1-indexed

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### How to Use the Code:
1. The function `last_one_standing(n)` computes the last person standing for \( n \) people.
2. The program reads the input directly from standard input, which is suitable for competitive programming environments.
3. The result is printed as the last person's number in a 1-indexed format.

### Complexity:
- **Time Complexity**: \( O(n) \) due to the single loop iterating from 2 to \( n \).
- **Space Complexity**: \( O(1) \) as we only use a few variables for computation.

This solution efficiently handles the upper limit of \( n \) and provides the correct output as required by the problem statement.