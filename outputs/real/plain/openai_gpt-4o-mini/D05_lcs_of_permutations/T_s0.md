To solve the problem of finding the length of the longest common subsequence (LCS) between two permutations of the same set of integers, we can utilize a more efficient approach than the traditional dynamic programming method. Given that both sequences are permutations of the same numbers, we can leverage the positions of the elements in one sequence to transform the problem into finding the longest increasing subsequence (LIS) in a transformed sequence.

Here's a step-by-step breakdown of the approach:

1. **Mapping Positions**: Create a mapping of the elements in the second sequence to their indices. This allows us to convert the first sequence into a sequence of indices based on their positions in the second sequence.

2. **Transform the First Sequence**: Using the mapping, transform the first sequence into a sequence of indices.

3. **Find LIS**: The problem of finding the longest common subsequence now reduces to finding the longest increasing subsequence in the transformed sequence of indices.

4. **Efficient LIS Calculation**: We can find the LIS in O(n log n) time using a combination of dynamic programming and binary search.

Here's the complete Python program implementing this approach:

```python
import sys
import bisect

def longest_common_subsequence(n, a, b):
    # Step 1: Create a mapping of values in b to their indices
    position_map = {value: index for index, value in enumerate(b)}
    
    # Step 2: Transform a into a sequence of indices based on b
    transformed_a = [position_map[value] for value in a]
    
    # Step 3: Find the length of the longest increasing subsequence in transformed_a
    lis = []
    
    for value in transformed_a:
        pos = bisect.bisect_left(lis, value)
        if pos == len(lis):
            lis.append(value)
        else:
            lis[pos] = value
    
    return len(lis)

if __name__ == "__main__":
    input = sys.stdin.read
    data = input().splitlines()
    
    n, m = map(int, data[0].split())
    a = list(map(int, data[1].split()))
    b = list(map(int, data[2].split()))
    
    result = longest_common_subsequence(n, a, b)
    print(result)
```

### Explanation of the Code:
- We read the input and parse the two sequences.
- We create a dictionary `position_map` that maps each element in sequence `b` to its index.
- We then transform sequence `a` into `transformed_a` using this mapping.
- We use a list `lis` to keep track of the longest increasing subsequence found so far. For each index in `transformed_a`, we determine its position in `lis` using binary search (`bisect.bisect_left`).
- If the position is equal to the length of `lis`, it means we can extend our LIS. Otherwise, we replace the existing value at that position to maintain the smallest possible tail values.
- Finally, the length of `lis` gives us the length of the longest common subsequence, which we print as the result.

This approach is efficient and works well within the problem's constraints.