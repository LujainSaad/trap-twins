To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers in order without any spaces. The positions start at 1. The challenge is to efficiently determine the digit at a given position, especially since the position can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The infinite string is constructed by writing all positive integers in sequence: 1, 2, 3, 4, ..., 10, 11, etc. The key observation is that numbers can be grouped by their digit lengths:
   - **Group 1**: Numbers with 1 digit (1-9), contributing 9 digits.
   - **Group 2**: Numbers with 2 digits (10-99), contributing 180 digits.
   - **Group 3**: Numbers with 3 digits (100-999), contributing 2700 digits, and so on.

2. **Intuition**: For a given position \(n\), we first determine which group (i.e., numbers of how many digits) the digit resides in. This involves subtracting the total digits of each group from \(n\) until \(n\) falls within the current group's digit count.

3. **Algorithm Selection**:
   - **Step 1**: Iterate through groups (1-digit numbers, 2-digit numbers, etc.), subtracting the total digits of each group from \(n\) until \(n\) is within the current group's digit count.
   - **Step 2**: Once the group \(k\) is identified, compute the specific number within this group that contains the digit. The number is derived as \(10^{k-1} + \text{offset}\), where the offset is calculated based on the remaining \(n\).
   - **Step 3**: Extract the specific digit from the identified number by converting the number to a string and accessing the appropriate character.

4. **Complexity Analysis**: The loop to determine the group runs in \(O(\log_{10} n)\) time because the number of groups is logarithmic relative to \(n\). The subsequent operations are constant time, making the overall complexity \(O(\log_{10} n)\), which is efficient for \(n\) up to \(10^{18}\).

### Solution Code
```python
def main():
    n = int(input().strip())
    k = 1
    while n > 9 * (10 ** (k-1)) * k:
        n -= 9 * (10 ** (k-1)) * k
        k += 1
        
    start = 10 ** (k-1)
    num_index = (n - 1) // k
    num = start + num_index
    digit_index = (n - 1) % k
    print(str(num)[digit_index])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The program reads an integer \(n\) representing the position in the infinite string.
2. **Group Identification**: The loop subtracts the total digits of each group (1-digit, 2-digit, etc.) from \(n\) until \(n\) falls within the current group \(k\).
3. **Number Calculation**: The starting number of the current group \(k\) is \(10^{k-1}\). The specific number within the group is found by dividing the remaining \(n\) (adjusted by subtracting 1 for zero-based indexing) by the digit length \(k\).
4. **Digit Extraction**: The exact digit within the identified number is determined by the remainder of the division (adjusted for zero-based indexing), and the digit is printed after converting the number to a string.

This approach efficiently narrows down the search space by leveraging the structure of digit groups, ensuring optimal performance even for very large values of \(n\).