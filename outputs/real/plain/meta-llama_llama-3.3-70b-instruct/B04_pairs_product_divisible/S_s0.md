```python
import sys

def count_teams(n, k, skills):
    """
    Count the number of teams that can be formed with skills divisible by k.

    Args:
    n (int): The number of players.
    k (int): The divisor for the total skill of a team.
    skills (list): A list of skills for each player.

    Returns:
    int: The number of teams that can be formed.
    """
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (skills[i] + skills[j]) % k == 0:
                count += 1
    return count

def main():
    """
    Read input from standard input and write output to standard output.
    """
    n, k = map(int, sys.stdin.readline().split())
    skills = list(map(int, sys.stdin.readline().split()))
    print(count_teams(n, k, skills))

if __name__ == "__main__":
    main()
```