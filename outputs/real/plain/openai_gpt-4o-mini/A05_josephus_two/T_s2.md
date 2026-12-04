To solve the problem of finding the last person standing in a circle where every second person is eliminated, we can utilize a mathematical approach based on the properties of powers of two.

The problem can be related to the Josephus problem, specifically the case where every second person is eliminated. The last person standing can be determined using the following steps:

1. Find the largest power of 2 that is less than or equal to `n`. This can be done using bit manipulation.
2. Calculate the difference between `n` and this largest power of 2.
3. The position of the last person standing can be derived from this difference.

The formula to find the last person standing is:
\[ \text{last\_person} = 2 \times (n - L) + 1 \]
where \( L \) is the largest power of 2 less than or equal to \( n \).

Here's the complete Python program implementing this logic:

```python
def last_one_standing(n):
    # Find the largest power of 2 less than or equal to n
    L = 1
    while L <= n:
        L *= 2
    L //= 2  # L is now the largest power of 2 less than or equal to n
    
    # Calculate the last person's position
    last_person = 2 * (n - L) + 1
    return last_person

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
1. **Function Definition**: The function `last_one_standing(n)` computes the last person standing given `n`.
2. **Finding the Largest Power of 2**: We start with `L = 1` and keep doubling it until it exceeds `n`. After the loop, we divide `L` by 2 to get the largest power of 2 that is less than or equal to `n`.
3. **Calculating the Last Person**: Using the derived formula, we compute the position of the last person standing.
4. **Input Handling**: The program reads an integer from standard input and prints the result.

### Complexity:
The time complexity of finding the largest power of 2 is \( O(\log n) \), which is efficient enough given the constraints \( 1 \leq n \leq 10^{18} \). The space complexity is \( O(1) \) since we are using a constant amount of space. 

This solution efficiently handles the problem even for large values of `n`.