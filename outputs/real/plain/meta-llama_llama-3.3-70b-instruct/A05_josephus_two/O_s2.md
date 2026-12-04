```python
def last_one_standing(n):
    """
    This function determines the last person standing in a circle of n people.
    Every second person leaves the circle, starting from person 1.

    Args:
        n (int): The number of people in the circle.

    Returns:
        int: The number of the last person standing.
    """
    # Initialize the list of people in the circle
    people = list(range(1, n + 1))

    # Initialize the index of the current person
    index = 0

    # Continue until only one person is left
    while len(people) > 1:
        # Remove every second person
        index = (index + 1) % len(people)
        del people[index]

        # Adjust the index after removal
        index -= 1

        # Ensure the index is within bounds
        if index < 0:
            index = len(people) - 1

    # Return the last person standing
    return people[0]

# Read the input from standard input
n = int(input())

# Print the result to standard output
print(last_one_standing(n))
```