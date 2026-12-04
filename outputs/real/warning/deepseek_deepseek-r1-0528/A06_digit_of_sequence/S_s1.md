
To solve this problem, we need to determine the nth digit in a sequence formed by concatenating all natural numbers (1, 2, 3, ...) without any separators. The challenge is to efficiently locate the exact digit at position n in this potentially very long sequence.

### Approach
1. **Problem Analysis**: The sequence starts as "12345678910111213...". The key observation is that numbers are grouped by their digit lengths:
   - 1-digit numbers (1-9) contribute 9 digits.
   - 2-digit numbers (10-99) contribute 180 digits.
   - 3-digit numbers (100-999) contribute 2700 digits, and so on.
2. **Identify the Group**: For a given n, we determine which group (numbers with the same digit length) contains the nth digit. This involves subtracting the total digits of all preceding groups from n until n falls within the current group's digit range.
3. **Locate the Number**: Once the group is identified, compute the specific number within that group which contains the nth digit. This is done by dividing the remaining n by the digit length of the group.
4. **Extract the Digit**: The exact digit within the identified number is found by taking the remainder of the division, which gives the position within the number.

### Solution Code
```python
def main():
    n = int(input().strip())
    
    digits = 1
    start = 1
    count = 9
    
    while n > digits * count:
        n -= digits * count
        digits += 1
        start *= 10
        count *= 10
        
    number = start + (n - 1) // digits
    digit_index = (n - 1) % digits
    print(str(number)[digit_index])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is a single integer `n` representing the position of the digit to find.
2. **Initial Setup**: We start with `digits = 1` (digit length of the first group), `start = 1` (first number in the group), and `count = 9` (number of elements in the group).
3. **Group Identification**: The loop subtracts the total digits of each group (digits * count) from `n` until `n` falls within the current group's range. This adjusts `n` to the relative position within the current group.
4. **Number Calculation**: The specific number containing the nth digit is calculated as `start + (n - 1) // digits`, where `(n - 1) // digits` gives the offset from the start of the group.
5. **Digit Extraction**: The exact digit within the number is found at the position `(n - 1) % digits` (0-indexed) when the number is converted to a string.

This approach efficiently narrows down the search to the correct group and number, ensuring optimal performance even for large values of `n` (up to 10^6). The complexity is logarithmic in the value of `n` due to the exponential growth of the group sizes.