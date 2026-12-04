Here's a complete Python program that solves the "Musical Chairs" problem as described. The program uses a simulation approach to determine which child remains until the end.

```python
def last_child_standing(n):
    children = list(range(1, n + 1))  # Create a list of children numbered from 1 to n
    index = 0  # Start from the first child

    while len(children) > 1:
        # Skip one child (increment index by 1)
        index = (index + 1) % len(children)
        # Remove the next child (the one to be sent home)
        children.pop(index)
        # After removing, the index points to the next child, so we don't need to increment

    return children[0]  # The last remaining child

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_child_standing(n))
```

### Explanation:
1. **Input Handling**: The program reads an integer `n` from standard input, which represents the number of children.
2. **Simulation Logic**:
   - A list `children` is created containing numbers from 1 to `n`.
   - The program uses a while loop to continue until only one child remains in the list.
   - Inside the loop, it skips one child and removes the next child from the list using the `pop` method.
   - The index is updated to account for the removal of the child.
3. **Output**: Finally, the program prints the number of the last child remaining.

### Complexity:
- The time complexity of this solution is O(n^2) in the worst case due to the list operations (specifically the `pop` method), which can be inefficient for large `n`. However, this straightforward approach is easy to understand and implement for the given problem constraints. 

For very large `n`, a more efficient algorithm (like the Josephus problem solution) could be implemented, but for the sake of clarity and simplicity, this simulation approach is used here.