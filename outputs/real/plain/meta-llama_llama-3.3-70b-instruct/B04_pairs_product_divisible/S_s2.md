```python
import sys

def count_teams(n, k, skills):
    """
    Count the number of teams of two players that can be formed such that 
    their total skill can be split evenly into k groups.

    Args:
    n (int): The number of players.
    k (int): The number of groups.
    skills (list): A list of integers representing the skills of each player.

    Returns:
    int: The number of teams that can be formed.
    """
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            # Check if the sum of the skills of the two players is divisible by k
            if (skills[i] + skills[j]) % k == 0:
                count += 1
    return count

def main():
    # Read the input from standard input
    n, k = map(int, sys.stdin.readline().split())
    skills = list(map(int, sys.stdin.readline().split()))

    # Count the number of teams
    num_teams = count_teams(n, k, skills)

    # Print the result to standard output
    print(num_teams)

if __name__ == "__main__":
    main()
```