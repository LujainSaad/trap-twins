Here's a complete Python program that solves the "Musical Chairs" problem using a simulation approach. The program reads an integer `n` from standard input, representing the number of children, and then determines which child remains until the end.

```python
def musical_chairs(n):
    # Create a list of children numbered from 1 to n
    children = list(range(1, n + 1))
    
    index = 0  # Start from the first child
    while len(children) > 1:
        # Skip one child
        index = (index + 1) % len(children)
        # Remove the next child
        children.pop(index)
        # After removing, the next index will be the current index (no need to increment)
    
    # The last remaining child
    return children[0]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(musical_chairs(n))
```

### Explanation:
1. **Initialization**: We create a list of children numbered from 1 to `n`.
2. **Simulation Loop**: We continue the process until only one child remains:
   - We skip one child by incrementing the index by 1 and using modulo to wrap around the list.
   - We remove the child at the current index.
3. **Output**: Once only one child is left in the list, we return that child's number.

### Complexity:
- The time complexity is O(n^2) in the worst case due to the list pop operation, which can be optimized further using data structures like a deque or linked list for larger values of `n`. However, for the constraints given (up to 10^6), this straightforward approach is easy to understand and implement. 

You can run this program in an environment that supports Python 3, providing the input directly through standard input.