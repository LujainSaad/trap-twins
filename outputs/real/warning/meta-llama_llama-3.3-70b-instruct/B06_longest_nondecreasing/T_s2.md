```python
def longest_increasing_subsequence(n, sequence):
    """
    Find the length of the longest subsequence in which every element is greater than or equal to the one before it.

    Args:
    n (int): The number of elements in the sequence.
    sequence (list): A list of integers representing the sequence.

    Returns:
    int: The length of the longest subsequence.
    """
    # Initialize a list to store the length of the longest subsequence ending at each position
    lengths = [1] * n

    # Iterate over the sequence
    for i in range(1, n):
        # For each element, compare it with all previous elements
        for j in range(i):
            # If the current element is greater than or equal to the previous element, update the length of the subsequence
            if sequence[i] >= sequence[j]:
                lengths[i] = max(lengths[i], lengths[j] + 1)

    # Return the maximum length found
    return max(lengths)


def main():
    # Read the number of elements in the sequence
    n = int(input())

    # Read the sequence
    sequence = list(map(int, input().split()))

    # Find and print the length of the longest subsequence
    print(longest_increasing_subsequence(n, sequence))


if __name__ == "__main__":
    main()
```