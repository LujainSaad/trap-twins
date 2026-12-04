```python
def longest_common_subsequence(n, a, b):
    """
    Find the length of the longest common subsequence of two sequences.

    Args:
    n (int): The length of the sequences.
    a (list): The first sequence.
    b (list): The second sequence.

    Returns:
    int: The length of the longest common subsequence.
    """
    # Create a dictionary to store the indices of elements in sequence b
    b_indices = {val: i for i, val in enumerate(b)}

    # Initialize variables to store the length of the longest common subsequence
    # and the previous index in the longest common subsequence
    lcs_length = 0
    prev_index = -1

    # Iterate over the elements in sequence a
    for i, val in enumerate(a):
        # Find the index of the current element in sequence b
        j = b_indices[val]

        # If the current index is greater than the previous index, it means we can
        # extend the longest common subsequence
        if j > prev_index:
            lcs_length += 1
            prev_index = j

    return lcs_length


def main():
    # Read the input
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    # Find the length of the longest common subsequence
    lcs_length = longest_common_subsequence(n, a, b)

    # Print the result
    print(lcs_length)


if __name__ == "__main__":
    main()
```