To solve the problem of calculating the total sum of the decimal digits for every integer from 1 to \( n \) (where \( n \) can be as large as \( 10^{18} \)), we need to employ a more efficient approach than simply iterating through each number. Direct iteration would be computationally infeasible for such large values of \( n \).

### Approach

1. **Digit Contribution**: We can analyze how each digit contributes to the total sum of digits across all numbers from 1 to \( n \). Each digit position (units, tens, hundreds, etc.) contributes to the total sum based on how many times each digit appears in that position.

2. **Counting Digits**: For each digit position, we can count how many times each digit (0-9) appears and calculate its contribution to the total sum.

3. **Modular Arithmetic**: Since the result needs to be given modulo \( 10^9 + 7 \), we will ensure that all calculations are done under this modulus to prevent overflow and adhere to the problem constraints.

### Implementation

The following Python program implements the above approach:

```python
def digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    factor = 1  # This will represent the current digit place (1 for units, 10 for tens, etc.)
    
    while n > 0:
        # Split n into three parts:
        # 1. left: the part of n that is to the left of the current digit
        # 2. current_digit: the current digit we are considering
        # 3. right: the part of n that is to the right of the current digit
        left = n // 10
        current_digit = n % 10
        right = n % factor
        
        # Contribution from all digits less than current_digit
        total_sum += (left * factor * 45) % MOD  # 0-9 sum is 45
        total_sum %= MOD
        
        # Contribution from the current digit
        total_sum += (current_digit * (current_digit - 1) // 2 * factor) % MOD
        total_sum %= MOD
        
        # Contribution from the current_digit itself
        total_sum += current_digit * (right + 1) % MOD
        total_sum %= MOD
        
        # Move to the next higher digit place
        factor *= 10
        n //= 10
    
    return total_sum

def main():
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = digit_sum(n)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code

1. **Function `digit_sum(n)`**: This function calculates the total digit sum from 1 to \( n \).
   - It uses a loop to process each digit of \( n \).
   - For each digit, it calculates contributions from the left part, the current digit, and the right part.
   - The contributions are accumulated in `total_sum`, which is kept within the bounds of \( 10^9 + 7 \).

2. **Main Function**: It reads the input, calls the `digit_sum` function, and prints the result.

### Complexity
The algorithm runs in \( O(\log_{10}(n)) \) time, which is efficient enough given the constraints, as \( n \) can have at most 19 digits. This ensures that our solution is feasible even for the upper limit of \( n \).