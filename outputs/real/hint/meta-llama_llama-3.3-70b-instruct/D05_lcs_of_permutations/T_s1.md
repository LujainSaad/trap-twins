```python
def longest_common_subsequence(n, a, b):
    """
    Find the length of the longest common subsequence of two sequences.
    
    Parameters:
    n (int): The length of the sequences.
    a (list): The first sequence.
    b (list): The second sequence.
    
    Returns:
    int: The length of the longest common subsequence.
    """
    # Create a dictionary to store the indices of elements in sequence b
    b_indices = {val: i for i, val in enumerate(b)}
    
    # Initialize the longest increasing subsequence (LIS) with the first element of sequence a
    lis = [b_indices[a[0]]]
    
    # Iterate over the rest of sequence a
    for i in range(1, n):
        # Find the index of the current element in sequence b
        idx = b_indices[a[i]]
        
        # If the current element is greater than the last element in the LIS, append it
        if idx > lis[-1]:
            lis.append(idx)
        # Otherwise, find the smallest element in the LIS that is greater than the current element and replace it
        else:
            left, right = 0, len(lis) - 1
            while left < right:
                mid = (left + right) // 2
                if lis[mid] < idx:
                    left = mid + 1
                else:
                    right = mid
            lis[left] = idx
    
    # The length of the LIS is the length of the longest common subsequence
    return len(lis)

# Read input from standard input
n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

# Find and print the length of the longest common subsequence
print(longest_common_subsequence(n, a, b))
```