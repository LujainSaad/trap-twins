To solve this problem, we need to find the digit at a specific position in an infinite sequence formed by concatenating all positive integers. The sequence starts as "123456789101112131415...". The challenge is to efficiently determine the digit at the nth position without generating the entire sequence, especially since n can be as large as 1,000,000.

### Approach
1. **Problem Analysis**: The sequence is constructed by writing all positive integers in order without any spaces. The key observation is that numbers can be grouped by their digit lengths:
   - **1-digit numbers**: 1 to 9 (9 numbers, contributing 9 digits).
   - **2-digit numbers**: 10 to 99 (90 numbers, contributing 180 digits).
   - **3-digit numbers**: 100 to 999 (900 numbers, contributing 2700 digits).
   - **k-digit numbers**: There are \(9 \times 10^{k-1}\) numbers, each contributing \(k\) digits.

2. **Intuition**: For a given position \(n\), we determine which group (based on digit length) \(n\) falls into. This involves subtracting the total digits of each group from \(n\) until the remaining \(n\) fits within the current group's digit count.

3. **Algorithm Selection**:
   - **Step 1**: Initialize the digit length \(d = 1\).
   - **Step 2**: While \(n\) exceeds the total digits of the current group (i.e., \(9 \times 10^{d-1} \times d\)), subtract the group's digits from \(n\) and move to the next group (\(d++\)).
   - **Step 3**: Once the group is identified, compute the exact number within the group. The number is given by \(start + (n-1) // d\), where \(start = 10^{d-1}\).
   - **Step 4**: The digit within the identified number is at position \((n-1) \% d\) (0-indexed) in the string representation of the number.

4. **Complexity Analysis**: The loop runs in \(O(\log_{10} n)\) time because the digit length \(d\) increases logarithmically with \(n\). For \(n \leq 10^6\), \(d\) is at most 6, making the solution efficient.

### Solution Code
```python
def main():
    n = int(input().strip())
    d = 1
    while n > 9 * (10 ** (d-1)) * d:
        n -= 9 * (10 ** (d-1)) * d
        d += 1
        
    start = 10 ** (d-1)
    num = start + (n - 1) // d
    s = str(num)
    print(s[(n - 1) % d])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read as an integer \(n\), representing the position in the sequence.
2. **Group Identification**: The loop subtracts the total digits of each group (1-digit, 2-digit, etc.) from \(n\) until \(n\) falls within the current group's digit count.
3. **Number Calculation**: Once the group is identified, the starting number of the group is \(10^{d-1}\). The exact number containing the nth digit is calculated as \(start + (n-1) // d\).
4. **Digit Extraction**: The digit within the identified number is found at the position \((n-1) \% d\) in its string representation, which is then printed.

This approach efficiently narrows down the search to the relevant group and number, avoiding the need to generate the entire sequence up to \(n\), thus optimizing both time and space complexity.