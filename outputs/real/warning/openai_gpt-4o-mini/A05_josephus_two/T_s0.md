To solve the problem of finding the last person standing in a circle where every second person is eliminated, we can leverage a well-known mathematical result related to the Josephus problem. 

The Josephus problem can be solved using a recursive relation, but for our case, we can derive a formula that allows us to compute the result efficiently, even for very large values of `n` (up to \(10^{18}\)).

### Explanation of the Approach:

1. **Understanding the Pattern**:
   - The elimination process can be observed as a pattern where the last person standing can be derived from the binary representation of the number of people.
   - If `n` is expressed in binary, the last person standing can be computed using the formula:
     \[
     J(n) = 2 \times (n - 2^L) + 1
     \]
     where \( L \) is the largest power of 2 less than or equal to \( n \).

2. **Finding the Largest Power of 2**:
   - The largest power of 2 less than or equal to `n` can be found using bit manipulation. Specifically, we can use the property that \( 2^L \) can be derived from the highest bit set in `n`.

3. **Implementation**:
   - We will read the input, compute the largest power of 2 less than or equal to `n`, and then apply the formula to find the last person standing.

Here's the complete Python program implementing the above logic:

```python
def last_one_standing(n):
    # Find the largest power of 2 less than or equal to n
    power_of_2 = 1
    while power_of_2 <= n:
        power_of_2 <<= 1
    power_of_2 >>= 1  # Go back to the last valid power of 2

    # Calculate the position of the last person standing
    last_person = 2 * (n - power_of_2) + 1
    return last_person

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
- The function `last_one_standing(n)` computes the last person standing based on the derived formula.
- We use a loop to find the largest power of 2 that is less than or equal to `n`.
- Finally, we compute the last person's position using the formula and return it.
- The program reads input directly from standard input, which is suitable for competitive programming environments.

### Complexity:
- The time complexity of finding the largest power of 2 is \( O(\log n) \), which is efficient enough given the constraints \( 1 \leq n \leq 10^{18} \). The overall space complexity is \( O(1) \) since we are using a constant amount of space.