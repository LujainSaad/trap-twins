The problem at hand is a variation of the well-known Josephus problem, specifically the case where every second person is eliminated in a circular manner. Given the constraints where \( n \) can be as large as \( 10^{18} \), we need an efficient solution that avoids simulating the entire elimination process.

### Understanding the Problem

When we eliminate every second person in a circle, we can derive a mathematical formula to find the last person standing without simulating the entire process. The last person standing can be determined using the properties of powers of two.

### Key Insight

1. **Binary Representation**: The position of the last person standing can be derived from the largest power of 2 less than or equal to \( n \). Let's denote this power of 2 as \( L \).
2. **Calculation**: The last person standing can be calculated using the formula:
   \[
   \text{last\_person} = 2 \times (n - L) + 1
   \]
   where \( L \) is the largest power of 2 less than or equal to \( n \).

### Steps to Solve

1. Find the largest power of 2 less than or equal to \( n \).
2. Use the formula to compute the last person standing.

### Implementation

Here's the complete Python program that implements the above logic:

```python
def last_one_standing(n):
    # Find the largest power of 2 less than or equal to n
    L = 1
    while L <= n:
        L *= 2
    L //= 2  # L is now the largest power of 2 less than or equal to n
    
    # Calculate the last person standing
    last_person = 2 * (n - L) + 1
    return last_person

# Read input
n = int(input().strip())
# Get the result
result = last_one_standing(n)
# Print the result
print(result)
```

### Explanation of the Code

1. **Function Definition**: `last_one_standing(n)` computes the last person standing for a given \( n \).
2. **Finding Power of 2**: A loop is used to find the largest power of 2 that is less than or equal to \( n \).
3. **Final Calculation**: The last person standing is calculated using the derived formula.
4. **Input Handling**: The program reads an integer from standard input, computes the result, and prints it.

### Complexity

The time complexity of finding the largest power of 2 is \( O(\log n) \), which is efficient enough given the constraints. The space complexity is \( O(1) \) since we are using a constant amount of space. 

This solution efficiently handles the maximum constraint of \( n \) up to \( 10^{18} \) without any issues.