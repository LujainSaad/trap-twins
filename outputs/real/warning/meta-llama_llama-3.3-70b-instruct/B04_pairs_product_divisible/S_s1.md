```python
def count_teams(n, k, skills):
    """
    Count the number of teams of two players that can be formed such that their total skill can be split evenly into k groups.

    Args:
        n (int): The number of players.
        k (int): The number of groups.
        skills (list): A list of integers representing the skills of the players.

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
    n, k = map(int, input().split())
    skills = list(map(int, input().split()))
    print(count_teams(n, k, skills))


if __name__ == "__main__":
    main()
```