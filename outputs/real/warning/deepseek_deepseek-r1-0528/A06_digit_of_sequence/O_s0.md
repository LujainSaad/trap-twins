To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers in order. The key insight is recognizing that the numbers can be grouped by their digit lengths, and each group contributes a predictable number of digits to the overall string. 

### Approach
1. **Group Identification**: The positive integers are divided into groups based on their digit lengths:
   - **Group 1**: Numbers with 1 digit (1 to 9), contributing 9 digits.
   - **Group 2**: Numbers with 2 digits (10 to 99), contributing 180 digits (90 numbers × 2 digits each).
   - **Group 3**: Numbers with 3 digits (100 to 999), contributing 2700 digits (900 numbers × 3 digits each), and so on.
   
2. **Locate the Group**: For a given position `n`, iterate through the groups, subtracting the total digits of each group from `n` until the remaining `n` falls within the current group. This helps identify the digit length `d` of the target number.

3. **Find the Specific Number**: Once the group (digit length `d`) is identified, compute the starting number of the group (which is \(10^{d-1}\)). The exact number within the group is found by dividing the remaining `n` by `d` (adjusted for zero-based indexing).

4. **Extract the Digit**: Convert the identified number to a string and extract the specific digit at the calculated position within that number.

### Solution Code
```python
def main():
    n = int(input().strip())
    d = 1
    base = 1
    while n > 9 * base * d:
        n -= 9 * base * d
        d += 1
        base *= 10
        
    start = base
    num = start + (n - 1) // d
    digit = str(num)[(n - 1) % d]
    print(digit)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads the integer `n`, representing the position in the concatenated string.
2. **Group Processing**: The loop processes each digit-length group (starting from 1-digit numbers). For each group, it checks if `n` exceeds the total digits in the group (calculated as \(9 \times \text{base} \times \text{d}\)). If it does, it subtracts these digits from `n` and moves to the next group (incrementing `d` and updating `base` as \(10^{d-1}\)).
3. **Number Identification**: After determining the correct group, the starting number of the group is `base`. The exact number containing the target digit is found by adding the quotient of \((n-1) // d\) to `base`.
4. **Digit Extraction**: The target digit is extracted from the identified number by converting it to a string and accessing the character at the position \((n-1) \% d\).
5. **Output**: The extracted digit is printed.

This approach efficiently narrows down the search to the relevant group and number, ensuring optimal performance even for large values of `n` (up to \(10^6\)). The complexity is logarithmic in terms of the digit length, making it suitable for the given constraints.