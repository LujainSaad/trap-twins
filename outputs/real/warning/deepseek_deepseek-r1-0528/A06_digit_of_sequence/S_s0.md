To solve this problem, we need to determine the nth digit in a sequence formed by concatenating all natural numbers starting from 1 without any separators. The sequence looks like 123456789101112131415... and so on. The challenge is to efficiently find the nth digit in this sequence, especially given the constraint that n can be as large as 1,000,000.

### Approach
1. **Problem Analysis**: The sequence is formed by concatenating all natural numbers (1, 2, 3, ...). Each number contributes its digits to the sequence. For example, the number 10 contributes two digits '1' and '0'. The task is to find the nth digit in this sequence.

2. **Key Insight**: The natural numbers can be grouped based on their digit lengths:
   - 1-digit numbers: 1 to 9 (9 numbers, 9 digits)
   - 2-digit numbers: 10 to 99 (90 numbers, 180 digits)
   - 3-digit numbers: 100 to 999 (900 numbers, 2700 digits)
   - and so forth.

3. **Algorithm Selection**:
   - **Step 1**: Determine which group (numbers with `d` digits) the nth digit falls into. This involves subtracting the total digits of each group from `n` until the remaining `n` fits within the current group's digit count.
   - **Step 2**: Once the group is identified, calculate the specific number within that group which contains the nth digit. This is done by dividing the remaining `n` by the digit length `d` (adjusted for zero-based indexing).
   - **Step 3**: Extract the exact digit from the identified number by converting the number to a string and accessing the specific position derived from the remainder of the division in Step 2.

4. **Complexity Analysis**: The loop to determine the group runs in O(log n) time since the digit groups grow exponentially (each group is 10 times larger than the previous). For n up to 1,000,000, the loop runs at most 5-6 times. The subsequent operations are constant time, making the overall complexity O(log n).

### Solution Code
```python
def main():
    n = int(input().strip())
    d = 1
    while n > 9 * (10 ** (d-1)) * d:
        n -= 9 * (10 ** (d-1)) * d
        d += 1
        
    start = 10 ** (d-1)
    index = (n - 1) // d
    num = start + index
    digit_index = (n - 1) % d
    print(str(num)[digit_index])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is a single integer `n` representing the position of the digit to find.
2. **Group Identification**: The loop subtracts the total digits of each digit-length group (1-digit, 2-digits, etc.) from `n` until `n` is within the current group's digit count.
3. **Number Calculation**: Once the group is identified, the starting number of the group (e.g., 10 for 2-digit numbers) is determined. The specific number containing the nth digit is found by dividing the remaining `n` (adjusted for zero-based indexing) by the digit length `d`.
4. **Digit Extraction**: The exact digit is extracted from the identified number by converting it to a string and accessing the position derived from the remainder of the division in the previous step.
5. **Output**: The extracted digit is printed as the result.

This approach efficiently narrows down the search space by leveraging the structure of digit groups in natural numbers, ensuring optimal performance even for large values of `n`.