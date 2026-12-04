To solve the problem of calculating the total sum of the decimal digits for all integers from 1 to n, we can follow a straightforward approach. The key steps are:

1. **Iterate through each integer from 1 to n**.
2. **Calculate the sum of the digits for each integer**.
3. **Accumulate these sums**.
4. **Return the total modulo \(10^9 + 7\)**.

Given the constraints (with n being as large as \(10^6\)), our approach should be efficient enough. The digit sum for a number can be computed by converting the number to a string and summing the integer values of its characters, or by using arithmetic operations.

Here's the complete Python program that implements this logic:

```python
def digit_sum(n):
    total_sum = 0
    MOD = 10**9 + 7
    
    for i in range(1, n + 1):
        total_sum += sum(int(digit) for digit in str(i))
        total_sum %= MOD  # Keep the total_sum within the modulo
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = digit_sum(n)
    print(result)
```

### Explanation of the Code:

1. **Function Definition**: We define a function `digit_sum(n)` that computes the total digit sum for numbers from 1 to n.
2. **Initialization**: We initialize `total_sum` to 0 and define `MOD` as \(10^9 + 7\).
3. **Loop through Numbers**: We loop from 1 to n. For each number `i`, we convert it to a string and compute the sum of its digits using a generator expression.
4. **Modulo Operation**: After adding the digit sum of each number to `total_sum`, we take it modulo \(10^9 + 7\) to prevent overflow and adhere to the problem's requirements.
5. **Main Block**: We read the input, call the `digit_sum` function, and print the result.

### Performance:
This approach is efficient given the constraints, as it processes each number in a straightforward manner, and the operations involved (converting to string and summing digits) are manageable within the provided limits. The overall complexity is \(O(n \cdot d)\), where \(d\) is the average number of digits in the numbers from 1 to n, which is efficient enough for \(n\) up to \(10^6\).