Here's a complete Python program that solves the problem of calculating the sum of the digits of all integers from 1 to n, and then outputs the result modulo \(10^9 + 7\):

```python
def sum_of_digits(n):
    total_sum = 0
    for i in range(1, n + 1):
        total_sum += sum(int(digit) for digit in str(i))
    return total_sum

def main():
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    
    MOD = 10**9 + 7
    result = sum_of_digits(n) % MOD
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Function `sum_of_digits(n)`**: This function calculates the total sum of the digits for all integers from 1 to n. It iterates through each integer, converts it to a string to access its digits, converts each digit back to an integer, and sums them up.

2. **Main Function**: 
   - It reads the input value for n.
   - It defines the modulo constant \(10^9 + 7\).
   - It calls the `sum_of_digits` function and takes the result modulo \(10^9 + 7\).
   - Finally, it prints the result.

### Input/Output:
- The program reads from standard input and expects a single integer.
- It outputs the computed sum modulo \(10^9 + 7\).

### Performance:
This solution is efficient for the given constraints (1 ≤ n ≤ 10^6) as it directly computes the sum of digits in a straightforward manner. The complexity is O(n * d), where d is the average number of digits in numbers from 1 to n, which is manageable within the limits.