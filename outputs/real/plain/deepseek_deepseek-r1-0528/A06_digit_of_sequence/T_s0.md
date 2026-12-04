To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers in order without any spaces. The positions start at 1. The challenge is to efficiently determine the digit at a given position, especially since the position can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The infinite string is constructed by writing all positive integers in sequence: 123456789101112131415... The task is to find the digit at the nth position in this string.
2. **Key Insight**: The numbers in the sequence can be grouped by their digit lengths:
   - 1-digit numbers (1-9): 9 numbers, contributing 9 digits.
   - 2-digit numbers (10-99): 90 numbers, contributing 180 digits.
   - 3-digit numbers (100-999): 900 numbers, contributing 2700 digits.
   - And so on for numbers with more digits.
3. **Algorithm Selection**:
   - **Step 1**: Determine which group (k-digit numbers) the nth digit falls into by iteratively subtracting the total digits of each group from n until the remaining n fits within the current group.
   - **Step 2**: Once the correct group is identified, calculate the specific number within that group which contains the nth digit. This is done by dividing the remaining n by the digit length (k) to find how many numbers have been fully included before the target digit.
   - **Step 3**: Extract the exact digit from the identified number by converting it into a string and accessing the appropriate character.

### Solution Code
```python
def main():
    n = int(input().strip())
    
    k = 1
    start = 1
    count = 9
    
    while n > k * count:
        n -= k * count
        k += 1
        start = start * 10
        count = count * 10
        
    passed = (n - 1) // k
    digit_index = (n - 1) % k
    num = start + passed
    num_str = str(num)
    print(num_str[digit_index])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The program reads the integer `n` which represents the position of the digit we need to find.
2. **Group Identification**: The loop iterates through each group of numbers (1-digit, 2-digit, etc.), subtracting the total digits of each group from `n` until the remaining `n` fits within the current group. This helps in identifying the group (k-digit numbers) where the nth digit is located.
3. **Number Calculation**: Within the identified group, the program calculates how many numbers have been fully processed before reaching the target digit (`passed = (n - 1) // k`). The actual number containing the nth digit is `start + passed`.
4. **Digit Extraction**: The specific digit within the identified number is found by converting the number to a string and accessing the character at the calculated index (`digit_index = (n - 1) % k`).
5. **Output**: The extracted digit is printed as the result.

This approach efficiently narrows down the search space by leveraging the structure of digit groups, making it feasible to handle very large values of `n` (up to \(10^{18}\)) without excessive computation.