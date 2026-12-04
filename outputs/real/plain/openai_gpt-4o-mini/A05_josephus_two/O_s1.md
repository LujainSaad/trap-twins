Here's a complete Python program that solves the "Last One Standing" problem using an efficient approach based on the Josephus problem. The program reads an integer `n` from standard input and outputs the number of the last person remaining in the circle.

```python
def last_one_standing(n):
    # Josephus problem solution for k=2
    last_position = 0  # This is the position for 1 person (0-indexed)
    for i in range(2, n + 1):
        last_position = (last_position + 2) % i
    return last_position + 1  # Convert back to 1-indexed

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation:
1. **Josephus Problem**: The problem can be solved using a known formula for the Josephus problem where every second person is eliminated. The position of the last person standing can be calculated iteratively.
  
2. **Iterative Calculation**: We start with one person (the base case) and iteratively calculate the position of the last person for each subsequent number of people up to `n`. The formula `(last_position + 2) % i` updates the position based on the elimination rule.

3. **1-Indexed Output**: Since the problem requires a 1-indexed output (people are numbered starting from 1), we add 1 to the final result before printing.

### Usage:
You can run this program in an environment that allows reading from standard input. It will read an integer `n`, compute the last person standing, and print the result.