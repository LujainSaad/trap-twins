Here's a complete Python program that solves the problem of computing the power sum \( (a^0 + a^1 + a^2 + ... + a^{n-1}) \mod m \):

```python
def power_sum(a, n, m):
    if a == 0:
        return 0 if n > 0 else 1  # 0^0 is generally considered as 1
    if n == 0:
        return 0  # No terms to sum
    
    total_sum = 0
    current_power = 1  # This represents a^0 initially

    for i in range(n):
        total_sum = (total_sum + current_power) % m
        current_power = (current_power * a) % m  # Update to a^(i+1)

    return total_sum

if __name__ == "__main__":
    import sys
    input_line = sys.stdin.read().strip()
    a, n, m = map(int, input_line.split())
    result = power_sum(a, n, m)
    print(result)
```

### Explanation:
1. **Function Definition**: The function `power_sum(a, n, m)` computes the required sum.
2. **Edge Cases**:
   - If \( a = 0 \), the sum is 0 for \( n > 0 \) (since all terms are 0), and we handle the case of \( 0^0 \) separately.
   - If \( n = 0 \), the sum is 0 since there are no terms to add.
3. **Loop**: We iterate from 0 to \( n-1 \), calculating \( a^i \) iteratively. We keep updating the `current_power` to represent \( a^{i+1} \) in each iteration.
4. **Modulo Operation**: We take the modulo \( m \) at each step to prevent overflow and ensure the result remains manageable.
5. **Input Handling**: The program reads from standard input, splits the input line into integers, and calls the `power_sum` function with these values.
6. **Output**: Finally, the result is printed.

This program efficiently computes the power sum even for large values of \( n \) (up to \( 10^6 \)) due to the iterative approach and modulo operations.