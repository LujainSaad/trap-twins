To solve the problem of counting the number of ordered pairs \((a, b)\) of positive integers such that \(a \cdot b \leq n\), we can take the following approach:

1. **Understanding the Problem**: We need to find all pairs \((a, b)\) where both \(a\) and \(b\) are positive integers and their product does not exceed \(n\). Since both \(a\) and \(b\) can be interchanged, each valid pair will be counted twice unless \(a = b\).

2. **Iterating through Possible Values**: We can iterate through all possible values of \(a\) from \(1\) to \(n\). For each value of \(a\), we can determine the maximum value of \(b\) such that \(a \cdot b \leq n\). This maximum value of \(b\) can be calculated as \(b \leq \frac{n}{a}\).

3. **Counting Valid Pairs**: For each \(a\), the number of valid \(b\) values is simply the integer part of \(\frac{n}{a}\). Therefore, for each \(a\), we can add this count to our total.

4. **Efficiency**: The approach runs in \(O(n)\) time, which is efficient enough given the constraints (with \(n\) up to \(10^6\)).

Here is the complete Python program that implements this logic:

```python
def count_rectangles(n):
    total_pairs = 0
    for a in range(1, n + 1):
        max_b = n // a  # Maximum value of b for the current a
        total_pairs += max_b  # Add the count of valid b's for this a
    return total_pairs

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = count_rectangles(n)
    print(result)
```

### Explanation of the Code:
- The function `count_rectangles(n)` computes the total number of valid pairs \((a, b)\).
- We loop through each integer \(a\) from \(1\) to \(n\).
- For each \(a\), we calculate the maximum possible \(b\) using integer division \(n // a\).
- We accumulate the count of valid \(b\) values into `total_pairs`.
- Finally, we read the input, call the function, and print the result.

### Example Walkthrough:
For \(n = 5\):
- \(a = 1\): \(b\) can be \(1, 2, 3, 4, 5\) (5 pairs)
- \(a = 2\): \(b\) can be \(1, 2\) (2 pairs)
- \(a = 3\): \(b\) can be \(1\) (1 pair)
- \(a = 4\): \(b\) can be \(1\) (1 pair)
- \(a = 5\): \(b\) can be \(1\) (1 pair)

Total pairs = 5 + 2 + 1 + 1 + 1 = 10, which matches the expected output.