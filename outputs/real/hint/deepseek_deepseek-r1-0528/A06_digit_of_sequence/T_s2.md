To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers. The challenge lies in efficiently determining the digit without generating the entire string, especially since the position can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The infinite string is constructed by concatenating all positive integers: "123456789101112131415...". The task is to find the digit at the \(n\)-th position (1-indexed) in this string. Given the constraints, generating the entire string is infeasible for large \(n\).

2. **Key Insight**: The integers in the string can be grouped by their digit lengths:
   - 1-digit numbers (1-9): 9 numbers, each contributing 1 digit, totaling 9 digits.
   - 2-digit numbers (10-99): 90 numbers, each contributing 2 digits, totaling 180 digits.
   - 3-digit numbers (100-999): 900 numbers, each contributing 3 digits, totaling 2700 digits.
   - And so on for higher digit groups.

3. **Algorithm Selection**:
   - **Step 1**: Determine which group (digit length) the \(n\)-th digit falls into by iteratively subtracting the total digits of each group from \(n\) until \(n\) is within the current group's digit count.
   - **Step 2**: Once the group is identified, compute the specific number within that group which contains the \(n\)-th digit. This involves:
     - Calculating the starting number of the group (e.g., 10 for 2-digit numbers).
     - Finding the index of the number within the group by integer division of the remaining \(n\) by the digit length.
     - Determining the exact digit within the number using the remainder from the division.

4. **Complexity Analysis**: The loop to determine the group runs in \(O(\log_{10} n)\) time since the number of digit-length groups is logarithmic in \(n\). The subsequent operations are constant time, making the overall complexity \(O(\log_{10} n)\), which is efficient for \(n\) up to \(10^{18}\).

### Solution Code
```python
def main():
    n = int(input().strip())
    d = 1
    while n > 9 * (10 ** (d-1)) * d:
        n -= 9 * (10 ** (d-1)) * d
        d += 1
    
    start = 10 ** (d-1)
    index_in_group = n - 1
    num_index = index_in_group // d
    digit_index = index_in_group % d
    number = start + num_index
    s = str(number)
    print(s[digit_index])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is a single integer \(n\) representing the position in the concatenated string.
2. **Finding the Group**: The loop iterates through digit-length groups (1-digit, 2-digit, etc.), subtracting the total digits of each group from \(n\) until \(n\) falls within the current group's digit count.
3. **Locating the Number**: Once the group is identified, the starting number of the group (e.g., 10 for 2-digit numbers) is determined. The remaining \(n\) value is used to compute:
   - The specific number within the group via integer division.
   - The exact digit within that number using the remainder from the division.
4. **Output**: The digit at the computed position in the identified number is printed.

This approach efficiently narrows down the search space using mathematical insights, avoiding the need for brute-force string generation and handling very large values of \(n\) with logarithmic complexity.