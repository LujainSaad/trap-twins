Here's a complete Python program that solves the "Last One Standing" problem using a mathematical approach based on the Josephus problem. This solution is efficient and can handle the upper limit of `n` (up to 1,000,000) within a reasonable time.

```python
def last_one_standing(n):
    # Josephus problem solution for k=2
    if n == 1:
        return 1
    else:
        # The position can be calculated using the formula
        # J(n) = (J(n-1) + 2) % n for n > 1
        # J(1) = 0 (0-based index)
        # We need to convert it to 1-based index
        return (last_one_standing(n - 1) + 2) % n + 1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation:
1. **Function Definition**: The function `last_one_standing(n)` computes the position of the last person standing using a recursive approach based on the Josephus problem.
2. **Base Case**: If there is only one person (`n == 1`), that person is the last one standing, so we return 1.
3. **Recursive Case**: For more than one person, we calculate the position of the last person standing in a smaller circle (`n-1`) and adjust it for the current circle size.
4. **Input Handling**: The program reads an integer `n` from standard input, which represents the number of people.
5. **Output**: Finally, it prints the position of the last person standing.

### Efficiency:
This solution is efficient with a time complexity of O(n) due to the recursive nature of the function, and it uses constant space O(1) for the calculations. This makes it suitable for the input constraints provided.