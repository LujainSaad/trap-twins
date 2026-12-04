```python
def find_shortest_streak(n, k, distances):
    """
    Find the shortest streak of consecutive days in which the runner ran at least K meters in total.

    Args:
    n (int): The number of days.
    k (int): The minimum total distance.
    distances (list): A list of distances for each day.

    Returns:
    int: The length of the shortest streak, or -1 if no streak reaches K.
    """
    min_length = float('inf')  # Initialize the minimum length to infinity

    # Iterate over all possible start indices
    for start in range(n):
        total_distance = 0  # Initialize the total distance for the current streak
        for end in range(start, n):
            total_distance += distances[end]  # Add the distance for the current day
            if total_distance >= k:  # If the total distance reaches K
                min_length = min(min_length, end - start + 1)  # Update the minimum length
                break  # Move to the next start index

    return -1 if min_length == float('inf') else min_length  # Return -1 if no streak reaches K


def main():
    n, k = map(int, input().split())  # Read the number of days and the minimum total distance
    distances = list(map(int, input().split()))  # Read the distances for each day
    print(find_shortest_streak(n, k, distances))  # Print the length of the shortest streak


if __name__ == "__main__":
    main()
```