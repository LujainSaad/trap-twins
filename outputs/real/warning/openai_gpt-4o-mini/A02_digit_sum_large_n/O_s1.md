To solve the problem of calculating the total sum of the decimal digits for every integer from 1 to n, we can follow these steps:

1. **Understand the Problem**: We need to compute the sum of the digits for each integer from 1 to n and then return the total sum modulo \(10^9 + 7\).

2. **Constraints**: The value of n can be as large as \(10^6\), which means our solution should be efficient enough to handle up to a million iterations.

3. **Approach**:
   - We can iterate through each integer from 1 to n.
   - For each integer, we can convert it to a string to easily access its digits, or we can repeatedly extract the last digit using modulus and integer division.
   - We will maintain a running total of the digit sums and apply the modulo operation to keep the numbers manageable.

4. **Implementation**: We will implement this in a single Python function that reads input, processes the data, and prints the result.

Here is the complete Python program:

```python
def digit_sum_total(n):
    MOD = 10**9 + 7
    total_sum = 0
    
    for i in range(1, n + 1):
        total_sum += sum(int(digit) for digit in str(i))
        total_sum %= MOD  # Keep the total within the bounds of MOD
    
    print(total_sum)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    digit_sum_total(n)
```

### Explanation of the Code:
- We define a function `digit_sum_total(n)` that computes the required sum.
- We initialize `MOD` to \(10^9 + 7\) to handle the modulo operation.
- We loop through each integer from 1 to n:
  - For each integer `i`, we convert it to a string and compute the sum of its digits using a generator expression.
  - We add this sum to `total_sum` and apply the modulo operation to keep `total_sum` within the limits.
- Finally, we print the result.

### Input/Output:
- The program reads an integer from standard input and outputs the total digit sum modulo \(10^9 + 7\).

This approach is efficient and straightforward, leveraging Python's ability to handle strings and integers seamlessly. The overall time complexity is O(n * d), where d is the average number of digits in numbers from 1 to n, which is manageable within the given constraints.