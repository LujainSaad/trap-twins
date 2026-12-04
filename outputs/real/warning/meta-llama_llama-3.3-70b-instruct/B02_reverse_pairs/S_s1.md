```python
def count_unhappy_pairs(n, heights):
    """
    Counts the number of pairs of students where the student on the left is strictly taller than the student on the right.

    Args:
        n (int): The number of students.
        heights (list): A list of integers representing the heights of the students.

    Returns:
        int: The number of unhappy pairs.
    """
    unhappy_pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            if heights[i] > heights[j]:
                unhappy_pairs += 1
    return unhappy_pairs


def main():
    # Read the number of students
    n = int(input())

    # Read the heights of the students
    heights = list(map(int, input().split()))

    # Count the number of unhappy pairs
    unhappy_pairs = count_unhappy_pairs(n, heights)

    # Print the result
    print(unhappy_pairs)


if __name__ == "__main__":
    main()
```