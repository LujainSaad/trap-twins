To solve the problem of finding the last person standing in a circle where every second person is eliminated, we can leverage a mathematical approach rather than simulating the entire elimination process, especially given the constraint that \( n \) can be as large as \( 10^{18} \).

The problem can be related to the well-known Josephus problem, specifically the case where every second person is eliminated. The solution can be derived using the properties of powers of two.

Here's the step-by-step breakdown of the solution:

1. **Understanding the Josephus Problem**: The position of the last person standing can be derived from the binary representation of the number of people. The last person standing can be calculated using the formula:
   \[
   J(n) = 2 \times (n - 2^L) + 1
   \]
   where \( L \) is the largest power of 2 less than or equal to \( n \).

2. **Finding the Largest Power of 2**: To find \( L \), we can use bit manipulation. The largest power of 2 less than or equal to \( n \) can be found by:
   - Using `1 << (n.bit_length() - 1)`, which gives us \( 2^L \).

3. **Calculating the Last Person**: Once we have \( 2^L \), we can plug it into the formula to find the last person standing.

Here is the complete Python program that implements this logic:

```python
def last_one_standing(n):
    if n == 1:
        return 1
    # Find the largest power of 2 less than or equal to n
    largest_power_of_2 = 1 << (n.bit_length() - 1)
    # Calculate the position of the last person standing
    last_person = 2 * (n - largest_power_of_2) + 1
    return last_person

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
- The function `last_one_standing` computes the last person standing based on the input \( n \).
- It first checks if \( n \) is 1, in which case the answer is trivially 1.
- It calculates the largest power of 2 less than or equal to \( n \) using bit manipulation.
- Finally, it computes the last person's position using the derived formula and returns it.
- The program reads from standard input and prints the result.

### Complexity:
The time complexity of this solution is \( O(1) \) since it involves a few arithmetic operations and bit manipulations, making it efficient even for the upper limit of \( n \).