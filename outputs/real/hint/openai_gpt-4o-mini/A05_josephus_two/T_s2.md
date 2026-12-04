To solve the problem of determining the last person standing in a circle after every second person is eliminated, we can utilize a mathematical approach rather than simulating the elimination process directly. This is crucial given the constraint that \( n \) can be as large as \( 10^{18} \).

The problem can be related to the well-known Josephus problem, specifically the case where every second person is eliminated. The solution can be derived using the properties of powers of two.

### Key Insight:
1. The last person standing can be determined using the formula:
   \[
   J(n) = 2 \times (n - 2^L) + 1
   \]
   where \( L \) is the largest power of 2 less than or equal to \( n \). This means \( 2^L \) is the largest power of 2 that fits within \( n \).

### Steps to Solve:
1. Calculate the largest power of 2 less than or equal to \( n \).
2. Use the formula to find the last person standing.

### Implementation:
Here's the complete Python program that implements this logic:

```python
def last_one_standing(n):
    # Find the largest power of 2 less than or equal to n
    power_of_two = 1
    while power_of_two <= n:
        power_of_two *= 2
    power_of_two //= 2  # Go back to the last valid power of 2

    # Calculate the position of the last person standing
    last_person = 2 * (n - power_of_two) + 1
    return last_person

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
- The function `last_one_standing(n)` computes the last person standing using the derived formula.
- We first find the largest power of 2 that is less than or equal to \( n \) by continuously multiplying by 2 until we exceed \( n \).
- We then apply the formula to get the last person's position.
- The program reads an integer \( n \) from standard input and prints the result.

### Complexity:
The algorithm runs in \( O(\log n) \) time due to the loop that finds the largest power of 2, which is efficient enough given the constraints.