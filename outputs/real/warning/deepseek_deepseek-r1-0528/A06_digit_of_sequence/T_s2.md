To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers in order. The string starts as "123456789101112131415...". The challenge is to efficiently determine the digit at a given position, especially considering the constraints where the position can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The infinite string is constructed by writing all positive integers in sequence without any separators. The key observation is that numbers are grouped by their digit lengths:
   - 1-digit numbers (1-9) contribute 9 digits.
   - 2-digit numbers (10-99) contribute 180 digits (90 numbers × 2 digits each).
   - 3-digit numbers (100-999) contribute 2,700 digits (900 numbers × 3 digits each), and so on.

2. **Intuition**: For a given position \(n\), we first determine which group (numbers with \(d\) digits) contains the \(n\)-th digit. This involves subtracting the total digits of all previous groups until \(n\) falls within the current group.

3. **Algorithm Selection**:
   - **Step 1**: Iterate through digit lengths \(d\) starting from 1. For each \(d\), calculate the total digits contributed by all numbers with \(d\) digits (i.e., \(9 \times 10^{d-1} \times d\)). Subtract this from \(n\) until \(n\) is within the range of the current group.
   - **Step 2**: Once the group is identified, compute the specific number within the group that contains the \(n\)-th digit. The number is given by \(10^{d-1} + \text{offset}\), where the offset is \((n-1) // d\).
   - **Step 3**: Determine the exact digit within the identified number by taking the remainder \((n-1) \% d\), which gives the position of the digit in the number (0-indexed).

4. **Complexity Analysis**: The loop to determine the group runs in \(O(\log_{10} n)\) time since the number of digit lengths \(d\) is logarithmic in \(n\). The subsequent operations (arithmetic and string conversion) are constant time relative to \(d\), making the overall complexity \(O(\log n)\), which is efficient for \(n \leq 10^{18}\).

### Solution Code
```python
def main():
    n = int(input().strip())
    d = 1
    while n > 9 * (10 ** (d-1)) * d:
        n -= 9 * (10 ** (d-1)) * d
        d += 1
    num = 10 ** (d-1) + (n - 1) // d
    s = str(num)
    idx = (n - 1) % d
    print(s[idx])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is a single integer \(n\) representing the position in the infinite string.
2. **Finding the Group**: The loop iterates over possible digit lengths \(d\). For each \(d\), it checks if \(n\) exceeds the total digits contributed by numbers with \(d\) digits. If so, it subtracts these digits from \(n\) and increments \(d\) to move to the next group.
3. **Identifying the Number**: After determining the correct group (digit length \(d\)), the specific number containing the \(n\)-th digit is calculated as \(10^{d-1} + \text{offset}\), where the offset is \((n-1) // d\).
4. **Extracting the Digit**: The exact digit within the identified number is found by converting the number to a string and accessing the character at the position \((n-1) \% d\) (0-indexed).
5. **Output**: The digit at the computed position is printed.

This approach efficiently narrows down the search space by leveraging the structure of digit groups, ensuring optimal performance even for very large values of \(n\).