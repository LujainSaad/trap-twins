To solve this problem, we need to find the digit at a specific position in an infinite string formed by concatenating all positive integers in order. The positions are 1-indexed, meaning the first digit is at position 1. The challenge is to efficiently determine the digit at a given position without constructing the entire string, especially since the position can be as large as \(10^{18}\).

### Approach
1. **Problem Analysis**: The infinite string is constructed by writing all positive integers in sequence without any spaces: "123456789101112131415...". The task is to find the digit at a specific position \(n\) in this string.
2. **Key Insight**: The numbers in the string can be grouped by their digit lengths:
   - **1-digit numbers**: 1 to 9 (9 numbers, 9 digits).
   - **2-digit numbers**: 10 to 99 (90 numbers, 180 digits).
   - **3-digit numbers**: 100 to 999 (900 numbers, 2700 digits).
   - And so on.
3. **Algorithm Selection**:
   - **Step 1**: Determine which group (digit-length) the \(n\)-th digit falls into by iteratively subtracting the total digits of each group from \(n\) until \(n\) is within the current group's digit count.
   - **Step 2**: Once the group is identified, compute the specific number within that group which contains the \(n\)-th digit. This is done by dividing the remaining \(n\) by the digit-length of the group.
   - **Step 3**: The exact digit within the identified number is found by taking the remainder of the division from the previous step, which gives the position within the number.

### Solution Code
```python
def main():
    n = int(input().strip())
    
    d = 1
    start = 1
    count = 9
    
    while n > d * count:
        n -= d * count
        d += 1
        start *= 10
        count *= 10
        
    passed = (n - 1) // d
    num = start + passed
    digit_index = (n - 1) % d
    s = str(num)
    print(s[digit_index])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read as an integer \(n\), representing the position of the digit we need to find.
2. **Initial Setup**: Variables `d` (current digit length), `start` (first number in the current group), and `count` (number of integers in the current group) are initialized to handle 1-digit numbers.
3. **Finding the Group**: The loop continues to subtract the total digits of each group (calculated as \(d \times \text{count}\)) from \(n\) until \(n\) falls within the current group's digit count. This adjusts \(n\) to be the relative position within the current group.
4. **Identifying the Number**: The number containing the \(n\)-th digit is found by calculating how many complete numbers fit into the remaining \(n\) (using integer division) and adding this to the starting number of the group.
5. **Extracting the Digit**: The exact digit within the identified number is determined by the remainder of the division, which gives the position within the number's string representation.
6. **Output**: The digit at the computed position is printed.

This approach efficiently narrows down the search space by leveraging the structure of digit groups, making it feasible to handle very large values of \(n\) without constructing the entire string.