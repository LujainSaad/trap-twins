To solve the problem of forming teams of two players such that their combined skill is divisible by a given integer \( k \), we can utilize the properties of modular arithmetic. The key insight is that for two players with skills \( a[i] \) and \( a[j] \) (where \( i \neq j \)), the condition for their combined skill to be divisible by \( k \) can be expressed as:

\[
(a[i] + a[j]) \mod k = 0
\]

This can be rewritten using modular properties:

\[
(a[i] \mod k + a[j] \mod k) \mod k = 0
\]

This means that the sum of the remainders when \( a[i] \) and \( a[j] \) are divided by \( k \) should also be divisible by \( k \). 

To implement this, we can follow these steps:

1. Calculate the remainder of each player's skill when divided by \( k \).
2. Count how many players fall into each remainder category (from 0 to \( k-1 \)).
3. For each unique pair of remainders, check if their sum is divisible by \( k \) and count the valid pairs.

Here's the complete Python program that implements this logic:

```python
def count_teams(n, k, skills):
    # Step 1: Count occurrences of each remainder
    remainder_count = [0] * k
    
    for skill in skills:
        remainder = skill % k
        remainder_count[remainder] += 1
    
    # Step 2: Count valid pairs
    total_teams = 0
    
    # Handle the case where both players have a remainder of 0
    total_teams += (remainder_count[0] * (remainder_count[0] - 1)) // 2
    
    # Handle pairs of remainders
    for r in range(1, (k // 2) + 1):
        if r == k - r:  # Special case where both remainders are the same
            total_teams += (remainder_count[r] * (remainder_count[r] - 1)) // 2
        else:
            total_teams += remainder_count[r] * remainder_count[k - r]
    
    return total_teams

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
k = int(data[1])
skills = list(map(int, data[2:n+2]))

# Calculate the number of teams
result = count_teams(n, k, skills)

# Print the result
print(result)
```

### Explanation of the Code:
1. **Input Handling**: We read all input at once and split it into manageable parts.
2. **Remainder Counting**: We create an array `remainder_count` to keep track of how many players have each possible remainder when their skill is divided by \( k \).
3. **Team Counting**:
   - We first handle the special case of remainder 0, where we can form teams from players with the same remainder.
   - Then, we iterate through possible remainders from 1 to \( k/2 \) and count valid pairs.
   - If \( r \) equals \( k - r \), we handle it similarly to the zero case.
4. **Output**: Finally, we print the total number of valid teams.

This approach is efficient and runs in \( O(n + k) \), making it suitable for the input limits provided.