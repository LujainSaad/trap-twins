To solve the problem of finding the last person standing in a circle where every second person is eliminated, we can leverage a mathematical approach rather than simulating the elimination process, especially since `n` can be as large as \(10^{18}\).

The problem is a variant of the Josephus problem, specifically the case where every second person is eliminated. The solution can be derived using the properties of powers of 2.

### Key Insight:
1. The last person standing can be determined using the largest power of 2 less than or equal to `n`. Let's denote this power as \( L \).
2. The position of the last person can be calculated using the formula:
   \[
   \text{last\_person} = 2 \times (n - L) + 1
   \]
   where \( n - L \) gives the number of people remaining after the last complete cycle of eliminations.

### Steps:
1. Find the largest power of 2 less than or equal to `n`.
2. Use the formula to compute the last person's position.

### Implementation:
Here's the complete Python program that implements the above logic:

```python
def last_one_standing(n):
    # Find the largest power of 2 less than or equal to n
    power_of_2 = 1
    while power_of_2 <= n:
        power_of_2 *= 2
    power_of_2 //= 2  # Go back to the last valid power of 2

    # Calculate the last person standing
    last_person = 2 * (n - power_of_2) + 1
    return last_person

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    print(last_one_standing(n))
```

### Explanation of the Code:
- The function `last_one_standing(n)` computes the last person standing based on the logic discussed.
- We use a loop to find the largest power of 2 that is less than or equal to `n`.
- After determining this power, we apply the formula to find the last person's position.
- The program reads input from standard input, which is suitable for competitive programming environments.

### Complexity:
- The time complexity of finding the largest power of 2 is \( O(\log n) \), which is efficient enough given the constraints. The space complexity is \( O(1) \) since we are using a constant amount of space. 

This solution efficiently handles the upper limit of \( n \) without needing to simulate the elimination process, making it suitable for very large inputs.