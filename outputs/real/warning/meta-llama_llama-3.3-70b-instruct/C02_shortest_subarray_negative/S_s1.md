```python
def find_shortest_streak(n, k, distances):
    """
    Find the shortest streak of consecutive days in which the runner ran at least K meters in total.

    Args:
    n (int): The number of days.
    k (int): The minimum total distance.
    distances (list): A list of distances run on each day.

    Returns:
    int: The length of the shortest streak, or -1 if no streak reaches K.
    """
    min_length = float('inf')  # Initialize the minimum length to infinity

    # Iterate over all possible streaks
    for i in range(n):
        total_distance = 0
        for j in range(i, n):
            total_distance += distances[j]
            # Check if the current streak reaches K
            if total_distance >= k:
                # Update the minimum length
                min_length = min(min_length, j - i + 1)
                break

    # Return the minimum length, or -1 if no streak reaches K
    return min_length if min_length != float('inf') else -1


def main():
    # Read the input
    n, k = map(int, input().split())
    distances = list(map(int, input().split()))

    # Find and print the shortest streak
    print(find_shortest_streak(n, k, distances))


if __name__ == "__main__":
    main()
```