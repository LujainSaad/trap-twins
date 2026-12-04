To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers (1, 2, 3, ...) without any spaces. The positions in the string are 1-indexed. The challenge is to efficiently determine the digit at the given position, especially considering the constraints where the position can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The infinite string is constructed by writing positive integers in order: "123456789101112131415...". The key observation is that numbers are grouped by their digit lengths:
   - 1-digit numbers (1-9): 9 numbers, contributing 9 digits.
   - 2-digit numbers (10-99): 90 numbers, contributing 180 digits.
   - 3-digit numbers (100-999): 900 numbers, contributing 2700 digits.
   - And so on for numbers with more digits.

2. **Intuition**: For a given position \(n\), we first determine which group (numbers with \(d\) digits) contains the \(n\)-th digit. This involves subtracting the total digits of all previous groups (groups with fewer digits) from \(n\) until the remaining \(n\) falls within the current group.

3. **Algorithm Selection**:
   - **Step 1**: Iterate through digit-length groups (starting from 1-digit numbers) and subtract the total digits of each group from \(n\) until \(n\) is less than or equal to the total digits of the current group.
   - **Step 2**: Once the correct group is identified, compute the specific number within the group that contains the \(n\)-th digit. This is done by dividing the remaining \(n\) by the digit length \(d\) to find the index of the number within the group.
   - **Step 3**: Extract the exact digit from the identified number by using the remainder from the division in Step 2.

4. **Complexity Analysis**: The loop to determine the correct group runs in \(O(\log_{10} n)\) time because the number of digit-length groups is logarithmic relative to \(n\). For \(n \leq 10^{18}\), the loop runs at most 17 times (since \(10^{18}\) has 19 digits, and groups are processed up to 17-digit numbers). The subsequent operations (division, modulo, and string conversion) are efficient, making the overall approach optimal for large \(n\).

### Solution Code
```python
def main():
    n = int(input().strip())
    d = 1
    while n > 9 * (10 ** (d-1)) * d:
        n -= 9 * (10 ** (d-1)) * d
        d += 1
        
    start = 10 ** (d-1)
    num_index = (n - 1) // d
    digit_index = (n - 1) % d
    number = start + num_index
    s = str(number)
    print(s[digit_index])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read as an integer \(n\), representing the position in the infinite string.
2. **Group Identification**: The loop subtracts the total digits of each digit-length group (starting from 1-digit numbers) from \(n\) until \(n\) is within the current group's digit count.
3. **Number Identification**: After identifying the correct group (with digit length \(d\)), the specific number within the group is calculated. The starting number of the group is \(10^{d-1}\). The number is found by adding the quotient of \((n-1)\) divided by \(d\) to the starting number.
4. **Digit Extraction**: The exact digit in the identified number is determined by the remainder of \((n-1)\) divided by \(d\), which gives the position within the number's string representation.
5. **Output**: The digit at the computed position is printed.

This approach efficiently narrows down the search space using mathematical properties of digit groups, ensuring optimal performance even for very large values of \(n\).