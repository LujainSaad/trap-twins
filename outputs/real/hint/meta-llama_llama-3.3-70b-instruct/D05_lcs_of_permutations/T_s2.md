```python
def longest_common_subsequence(n, a, b):
    """
    Find the length of the longest common subsequence of two permutations.

    Args:
    n (int): The length of the permutations.
    a (list): The first permutation.
    b (list): The second permutation.

    Returns:
    int: The length of the longest common subsequence.
    """
    # Create a dictionary to store the indices of elements in b
    b_indices = {x: i for i, x in enumerate(b)}

    # Initialize variables to keep track of the longest common subsequence
    longest_subsequence = 0
    current_subsequence = 0

    # Initialize variables to keep track of the previous element in the subsequence
    previous_element = -1
    previous_index = -1

    # Iterate over the elements of a
    for i, x in enumerate(a):
        # Find the index of the current element in b
        index_in_b = b_indices[x]

        # If the current element is to the right of the previous element in b,
        # it can be added to the current subsequence
        if index_in_b > previous_index:
            current_subsequence += 1
            previous_element = x
            previous_index = index_in_b
            longest_subsequence = max(longest_subsequence, current_subsequence)
        else:
            # If the current element is to the left of the previous element in b,
            # start a new subsequence
            current_subsequence = 1
            previous_element = x
            previous_index = index_in_b

    return longest_subsequence


# Read input from standard input
n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

# Find and print the length of the longest common subsequence
print(longest_common_subsequence(n, a, b))
```