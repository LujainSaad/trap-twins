```python
def longest_increasing_subsequence(sequence):
    """
    Find the length of the longest subsequence in which every element is strictly greater than the one before it.

    Args:
        sequence (list): A list of integers.

    Returns:
        int: The length of the longest increasing subsequence.
    """
    if not sequence:
        return 0

    # Initialize a list to store the length of the longest increasing subsequence ending at each position.
    lengths = [1] * len(sequence)

    # Iterate over the sequence.
    for i in range(1, len(sequence)):
        # For each element, compare it with all previous elements.
        for j in range(i):
            # If the current element is greater than the previous element, update the length of the subsequence.
            if sequence[i] > sequence[j]:
                lengths[i] = max(lengths[i], lengths[j] + 1)

    # Return the maximum length found.
    return max(lengths)


def main():
    # Read the number of elements in the sequence.
    n = int(input())

    # Read the sequence.
    sequence = list(map(int, input().split()))

    # Find and print the length of the longest increasing subsequence.
    print(longest_increasing_subsequence(sequence))


if __name__ == "__main__":
    main()
```