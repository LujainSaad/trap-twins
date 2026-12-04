To solve the problem of finding the last person standing in a circle where every second person is eliminated, we can utilize a mathematical approach based on the properties of powers of two.

The problem can be recognized as a variant of the Josephus problem, specifically for `k=2`. The last person standing can be derived using the following steps:

1. **Identify the largest power of 2 less than or equal to `n`**: This can be done using bit manipulation.
2. **Calculate the difference**: Subtract this power of 2 from `n`.
3. **Compute the last person standing**: The formula to find the last person is `2 * difference + 1`.

This approach is efficient and works in constant time, which is crucial given the constraints (up to \(10^{18}\)).

Here is the complete Python program implementing this logic:

```python
def last_one_standing(n):
    # Find the largest power of 2 less than or equal to n
    power_of_2 = 1
    while power_of_2 <= n:
        power_of_2 *= 2
    power_of_2 //= 2  # Go back to the largest power of 2 less than or equal to n

    # Calculate the difference
    difference = n - power_of_2

    # Calculate the last person standing
    last_person = 2 * difference + 1
    return last_person

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
1. **Function `last_one_standing(n)`**: This function computes the last person standing based on the input `n`.
2. **Finding the largest power of 2**: We use a loop to find the largest power of 2 that is less than or equal to `n`.
3. **Calculating the difference**: We subtract this power of 2 from `n`.
4. **Computing the last person**: Using the derived formula, we compute the last person standing.
5. **Main block**: Reads input from standard input, processes it, and prints the result.

### Usage:
To use this program, you can run it in an environment that allows reading from standard input. For example, you can provide input directly in a terminal or redirect input from a file. The program will output the number of the last person standing in the circle.