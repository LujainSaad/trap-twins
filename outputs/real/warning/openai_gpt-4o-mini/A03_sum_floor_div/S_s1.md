To solve the problem of counting the number of ordered pairs \((a, b)\) of positive integers such that \(a \cdot b \leq n\), we can use a systematic approach. The key insight is to iterate through possible values of \(a\) and determine how many valid values of \(b\) exist for each \(a\).

### Steps to Solve the Problem:

1. **Iterate through possible values of \(a\)**: Since \(a\) must be a positive integer, we can start from \(1\) and go up to \(n\).

2. **Determine the maximum value of \(b\)**: For each fixed \(a\), the condition \(a \cdot b \leq n\) can be rearranged to find the maximum \(b\):
   \[
   b \leq \frac{n}{a}
   \]
   This means that \(b\) can take any integer value from \(1\) to \(\left\lfloor \frac{n}{a} \right\rfloor\).

3. **Count the pairs**: For each \(a\), the number of valid \(b\) values is simply \(\left\lfloor \frac{n}{a} \right\rfloor\). We can sum these counts for all \(a\) from \(1\) to \(n\).

4. **Output the result**: Finally, print the total count of pairs.

### Implementation:

Here is the complete Python program that implements the above logic:

```python
def count_rectangles(n):
    total_pairs = 0
    for a in range(1, n + 1):
        total_pairs += n // a  # This gives the count of valid b for each a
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
- For each \(a\), we calculate how many integers \(b\) satisfy the condition using integer division `n // a`.
- We accumulate this count in `total_pairs`.
- Finally, we read the input, call the function, and print the result.

### Complexity:
The time complexity of this solution is \(O(n)\), which is efficient given the constraints \(1 \leq n \leq 10^6\). The space complexity is \(O(1)\) since we are using a constant amount of additional space. 

This approach efficiently counts the valid pairs while ensuring clarity and correctness.