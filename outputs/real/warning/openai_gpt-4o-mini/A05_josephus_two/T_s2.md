To solve the problem of finding the last person standing in a circle after every second person is eliminated, we can leverage a mathematical approach rather than simulating the elimination process, especially since `n` can be as large as \(10^{18}\).

This problem is a variant of the well-known Josephus problem, specifically the case where every second person is eliminated. The solution can be derived using the properties of powers of two.

### Key Observations:
1. The last person standing can be determined using the largest power of 2 less than or equal to `n`.
2. If `n` can be expressed as \( n = 2^m + l \) where \( l \) is the remainder when `n` is divided by the largest power of 2 less than or equal to `n`, the position of the last person can be calculated using the formula:
   \[
   \text{last\_person} = 2 \times l + 1
   \]
   where \( l = n - 2^m \).

### Steps to Solve:
1. Find the largest power of 2 less than or equal to `n`.
2. Calculate \( l \) as \( n - 2^m \).
3. Use the formula to find the last person standing.

### Python Implementation:
Here's the complete Python program that implements the above logic:

```python
def last_one_standing(n):
    # Find the largest power of 2 less than or equal to n
    power_of_two = 1
    while power_of_two <= n:
        power_of_two *= 2
    power_of_two //= 2  # Go back to the largest power of 2 less than or equal to n

    # Calculate l
    l = n - power_of_two
    
    # Calculate the last person standing
    last_person = 2 * l + 1
    return last_person

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
1. The function `last_one_standing(n)` computes the last person standing using the derived formula.
2. We find the largest power of 2 less than or equal to `n` by continuously multiplying by 2 until we exceed `n`.
3. We then calculate `l` and use it to find the last person standing.
4. The main block reads the input, calls the function, and prints the result.

### Complexity:
The algorithm runs in \( O(\log n) \) time due to the loop that finds the largest power of 2, which is efficient enough given the constraints.