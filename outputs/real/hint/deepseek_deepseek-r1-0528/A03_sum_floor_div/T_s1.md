To solve this problem, we need to compute the sum of the floor division of a given integer \( n \) by each integer from 1 to \( n \). The challenge lies in efficiently calculating this sum for very large values of \( n \) (up to \( 10^{12} \)) without resorting to a brute-force approach, which would be computationally infeasible.

### Approach
The key insight is recognizing that the values of \( \lfloor n/i \rfloor \) for consecutive integers \( i \) often repeat in blocks. Instead of processing each integer individually, we can group these integers into ranges where \( \lfloor n/i \rfloor \) remains constant. For each such range, we compute the contribution of all integers in the range to the sum in constant time.

1. **Initialization**: Start with \( i = 1 \) and initialize the total sum to 0.
2. **Iterate in Blocks**: For each current \( i \):
   - Compute \( q = \lfloor n/i \rfloor \). This value will be constant for a range of integers starting at \( i \).
   - Determine the largest integer \( r \) such that \( \lfloor n/j \rfloor = q \) for all \( j \) in the interval \([i, r]\). This \( r \) is given by \( \lfloor n/q \rfloor \).
   - Calculate the number of integers in the range \([i, r]\), which is \( r - i + 1 \).
   - Add \( q \times (r - i + 1) \) to the total sum.
   - Update \( i \) to \( r + 1 \) to skip to the next block.
3. **Termination**: The loop continues until \( i \) exceeds \( n \).

This approach efficiently reduces the number of iterations from \( O(n) \) to \( O(\sqrt{n}) \), making it feasible for very large \( n \).

### Solution Code
```python
def main():
    n = int(input().strip())
    total = 0
    i = 1
    while i <= n:
        q = n // i
        r = n // q
        count = r - i + 1
        total += q * count
        i = r + 1
    print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The integer \( n \) is read from standard input.
2. **Initialization**: The total sum is initialized to 0, and the starting index \( i \) is set to 1.
3. **Loop Through Blocks**:
   - **Compute Current Block Value (\( q \))**: The value \( \lfloor n/i \rfloor \) is computed for the current \( i \).
   - **Determine Block End (\( r \))**: The largest integer \( r \) such that \( \lfloor n/j \rfloor \) remains \( q \) for all \( j \) in \([i, r]\) is found using \( r = \lfloor n/q \rfloor \).
   - **Update Total Sum**: The product of \( q \) and the count of integers in the current block (\( r - i + 1 \)) is added to the total sum.
   - **Move to Next Block**: \( i \) is updated to \( r + 1 \) to skip the processed block.
4. **Output Result**: The computed total sum is printed.

This method efficiently processes the problem by leveraging mathematical insights to minimize the number of operations, making it suitable for very large values of \( n \).