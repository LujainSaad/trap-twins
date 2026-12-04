Here's a complete Python program that solves the problem of calculating the total sum of the decimal digits for every integer from 1 to n, and then outputs the result modulo \(10^9 + 7\):

```python
def digit_sum_total(n):
    MOD = 10**9 + 7
    total_sum = 0
    
    for i in range(1, n + 1):
        total_sum += sum(int(digit) for digit in str(i))
        total_sum %= MOD  # Keep the total_sum within the modulo
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = digit_sum_total(n)
    print(result)
```

### Explanation:
1. **Function Definition**: The function `digit_sum_total(n)` computes the total sum of the digits for all integers from 1 to n.
2. **Modulo Constant**: We define `MOD` as \(10^9 + 7\) to ensure that our results stay within the limits of typical integer sizes and to meet the problem's requirements.
3. **Loop Through Numbers**: We loop through each integer from 1 to n.
4. **Sum of Digits**: For each integer, we convert it to a string, iterate through each character (digit), convert it back to an integer, and sum these integers.
5. **Modulo Operation**: After adding the digit sum of each integer to `total_sum`, we take the modulo to prevent overflow.
6. **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming.
7. **Output**: Finally, it prints the result.

### Example Usage:
If you run the program and provide the input `12`, it will output `51`, which is the total sum of the digits from 1 to 12.