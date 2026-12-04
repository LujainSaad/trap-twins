To solve the problem of finding the length of the longest common subsequence (LCS) between two permutations of numbers from 1 to n, we can utilize a more efficient approach than the traditional dynamic programming method, which would be too slow for the input limits.

Given that both sequences are permutations of the same set of numbers, we can leverage the positions of elements in one sequence to transform the problem into finding the longest increasing subsequence (LIS) in a transformed sequence.

Here's a step-by-step breakdown of the approach:

1. **Mapping Positions**: Create a mapping from the values in the second sequence to their indices. This allows us to quickly find where each element of the first sequence appears in the second sequence.

2. **Transforming the First Sequence**: Using the mapping, transform the first sequence into a sequence of indices based on their positions in the second sequence. This transformed sequence will have the same relative order as the original sequence but will now represent the positions of the elements.

3. **Finding the Longest Increasing Subsequence**: The problem of finding the LCS now reduces to finding the LIS of this transformed sequence. We can efficiently compute the LIS using a binary search approach, which can be done in O(n log n) time.

Here is the complete Python program implementing this approach:

```python
def longest_common_subsequence(n, a, b):
    # Step 1: Create a mapping of values in b to their indices
    position_map = {value: index for index, value in enumerate(b)}
    
    # Step 2: Transform sequence a into a sequence of indices based on b
    transformed_a = [position_map[value] for value in a]
    
    # Step 3: Find the length of the longest increasing subsequence in transformed_a
    from bisect import bisect_left
    
    lis = []
    
    for value in transformed_a:
        pos = bisect_left(lis, value)
        if pos == len(lis):
            lis.append(value)
        else:
            lis[pos] = value
    
    return len(lis)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, m = map(int, data[0].split())
    a = list(map(int, data[1].split()))
    b = list(map(int, data[2].split()))
    
    result = longest_common_subsequence(n, a, b)
    print(result)
```

### Explanation of the Code:
- **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming.
- **Mapping Creation**: A dictionary is created to map each element of the second sequence to its index.
- **Transformation**: The first sequence is transformed into a sequence of indices using the mapping.
- **LIS Calculation**: The longest increasing subsequence is calculated using a list and binary search (`bisect_left`), which efficiently maintains the increasing order.
- **Output**: Finally, the length of the LIS, which corresponds to the length of the LCS, is printed.

This approach is efficient and works well within the problem's constraints.