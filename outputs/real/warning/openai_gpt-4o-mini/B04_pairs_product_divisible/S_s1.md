To solve the problem of forming teams of two players such that their combined skill is divisible by a given integer \( k \), we can utilize the properties of modular arithmetic. The key insight is that for two players with skills \( a_i \) and \( a_j \), their combined skill \( a_i + a_j \) is divisible by \( k \) if and only if:

\[
(a_i \mod k + a_j \mod k) \mod k = 0
\]

This means that the sum of their remainders when divided by \( k \) should be equal to \( k \) or \( 0 \).

### Steps to Solve the Problem:

1. **Calculate Remainders**: For each player's skill, compute the remainder when divided by \( k \).
2. **Count Remainders**: Use a frequency array to count how many players have each possible remainder (from \( 0 \) to \( k-1 \)).
3. **Form Teams**: For each unique pair of remainders, check if their sum is divisible by \( k \). If so, calculate the number of valid pairs that can be formed from players with those remainders.

### Implementation:

Here's the complete Python program that implements the above logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    k = int(data[1])
    skills = list(map(int, data[2:n+2]))
    
    # Step 1: Calculate remainders and count them
    remainder_count = [0] * k
    
    for skill in skills:
        remainder = skill % k
        remainder_count[remainder] += 1
    
    # Step 2: Calculate the number of valid teams
    teams_count = 0
    
    # Handle the case for remainder 0
    if remainder_count[0] > 1:
        teams_count += (remainder_count[0] * (remainder_count[0] - 1)) // 2
    
    # Handle pairs of remainders
    for r in range(1, (k // 2) + 1):
        if r == k - r:  # Special case where both remainders are the same
            if remainder_count[r] > 1:
                teams_count += (remainder_count[r] * (remainder_count[r] - 1)) // 2
        else:
            teams_count += remainder_count[r] * remainder_count[k - r]
    
    print(teams_count)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads the input values for \( n \) and \( k \), and the list of player skills.
2. **Remainder Calculation**: It computes the remainder for each skill and counts how many players have each remainder using a list `remainder_count`.
3. **Team Counting**:
   - It first checks for pairs of players whose skills both yield a remainder of \( 0 \).
   - Then, it iterates through possible remainders from \( 1 \) to \( k/2 \) to find pairs of remainders that sum to \( k \).
   - Special care is taken for the case where the remainder is exactly half of \( k \) (i.e., \( r = k/2 \)).
4. **Output**: Finally, it prints the total number of valid teams.

This approach is efficient with a time complexity of \( O(n + k) \), making it suitable for the input limits provided.