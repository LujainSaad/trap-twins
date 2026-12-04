To solve this problem, we need to determine the last digit on a paper tape that contains the concatenated sequence of house numbers (1, 2, 3, ...) when the tape is cut after the n-th digit. The challenge is to efficiently find this digit without generating the entire sequence up to n, especially since n can be as large as 1,000,000.

### Approach
1. **Problem Analysis**: The sequence of house numbers is concatenated without any separators, forming a long string like "12345678910111213...". The task is to find the digit at the n-th position in this string.
2. **Key Insight**: The sequence can be divided into segments where each segment contains numbers with the same number of digits (1-digit numbers: 1-9, 2-digit numbers: 10-99, etc.). Each segment contributes a specific number of digits to the total sequence.
3. **Algorithm Selection**:
   - **Group Identification**: Determine which group (segment) the n-th digit falls into. For example, 1-digit numbers contribute 9 digits, 2-digit numbers contribute 180 digits (90 numbers × 2 digits each), and so on.
   - **Position Calculation**: Once the group is identified, compute the exact number within that group where the n-th digit is located. This involves:
     - Calculating the remaining digits after accounting for all previous groups.
     - Determining the specific number in the current group by dividing the remaining digits by the number of digits per number in the group.
     - Finding the exact digit within the identified number by using modulo arithmetic.
4. **Complexity Analysis**: The algorithm efficiently narrows down the search by leveraging the logarithmic nature of digit groups. The loop runs in O(log n) time, making it suitable for large n (up to 10^6).

### Solution Code
```python
def main():
    n = int(input().strip())
    
    d = 1
    total_so_far = 0
    
    while True:
        start_d = 10 ** (d - 1)
        count_numbers = 9 * start_d
        total_digits_in_group = count_numbers * d
        
        if n <= total_so_far + total_digits_in_group:
            rem = n - total_so_far
            offset = (rem - 1) // d
            number = start_d + offset
            digit_index = (rem - 1) % d
            s = str(number)
            print(s[digit_index])
            break
        else:
            total_so_far += total_digits_in_group
            d += 1

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The program reads an integer `n`, representing the position of the digit to find.
2. **Initialization**: Variables `d` (current digit group) and `total_so_far` (cumulative digits processed) are initialized.
3. **Loop Through Digit Groups**:
   - For each group `d`, calculate the starting number (`start_d`), the count of numbers in the group (`count_numbers`), and the total digits contributed by the group (`total_digits_in_group`).
   - Check if `n` falls within the current group. If yes:
     - Compute the remaining digits (`rem`) after accounting for previous groups.
     - Determine the specific number in the group by dividing `rem` by the digits per number (`d`), adjusting for zero-based indexing.
     - Extract the exact digit from the identified number using modulo arithmetic.
   - If `n` exceeds the current group's digits, update `total_so_far` and proceed to the next group (`d += 1`).
4. **Output**: The identified digit is printed once found.

This approach efficiently locates the n-th digit by leveraging mathematical grouping and modular arithmetic, ensuring optimal performance even for large values of `n`.