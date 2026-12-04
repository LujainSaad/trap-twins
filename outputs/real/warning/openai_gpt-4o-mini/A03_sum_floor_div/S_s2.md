To solve the problem of counting the number of ordered pairs \((a, b)\) of positive integers such that \(a \cdot b \leq n\), we can take the following approach:

1. **Understanding the Constraints**: We need to find pairs where both \(a\) and \(b\) are positive integers and their product does not exceed \(n\). The constraints allow \(n\) to be as large as \(10^6\).

2. **Iterating Over Possible Values**: We can iterate over possible values of \(a\) from 1 to \(n\). For each value of \(a\), we can determine the maximum value of \(b\) such that \(a \cdot b \leq n\). This maximum value can be calculated as \(b_{\text{max}} = \left\lfloor \frac{n}{a} \right\rfloor\).

3. **Counting Pairs**: For each \(a\), the valid values of \(b\) range from 1 to \(b_{\text{max}}\). Thus, for each \(a\), there are exactly \(b_{\text{max}}\) valid pairs \((a, b)\).

4. **Summing Up**: We will sum the counts of valid pairs for each \(a\) to get the total number of ordered pairs.

Here is the complete Python program that implements this logic:

```python
def count_rectangles(n):
    total_pairs = 0
    for a in range(1, n + 1):
        b_max = n // a  # Maximum value of b for the current a
        total_pairs += b_max  # Count all pairs (a, b) for this a
    return total_pairs

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = count_rectangles(n)
    print(result)
```

### Explanation of the Code:
- The function `count_rectangles(n)` calculates the total number of ordered pairs \((a, b)\) for a given \(n\).
- We loop through each integer \(a\) from 1 to \(n\).
- For each \(a\), we compute the maximum \(b\) that satisfies \(a \cdot b \leq n\) using integer division (`n // a`).
- We accumulate the count of valid pairs in `total_pairs`.
- Finally, we read the input, call the function, and print the result.

### Complexity:
- The time complexity of this approach is \(O(n)\), which is efficient enough given the constraints \(1 \leq n \leq 10^6\).