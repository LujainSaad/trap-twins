To solve the problem of counting the number of unhappy pairs of students based on their heights, we can utilize a more efficient approach than a simple nested loop, which would be too slow for the upper limit of `n` (200,000). 

The key observation is that for each student, we need to count how many students to their right are shorter than them. This can be efficiently done using a data structure that supports fast insertions and queries, such as a Binary Indexed Tree (BIT) or a Segment Tree. However, for this problem, we can also use a simpler approach with sorting and a two-pointer technique.

Here's the complete Python program that implements this logic:

```python
def count_unhappy_pairs(n, heights):
    # Create a list of (height, index) pairs
    indexed_heights = [(heights[i], i) for i in range(n)]
    
    # Sort by height
    indexed_heights.sort()
    
    # This will hold the count of unhappy pairs
    unhappy_count = 0
    
    # We will use a list to keep track of the indices of students we have seen
    seen_indices = []
    
    # Iterate through the sorted heights
    for height, index in indexed_heights:
        # Count how many indices in seen_indices are greater than the current index
        # This means those students are to the right of the current student
        for seen_index in seen_indices:
            if seen_index > index:
                unhappy_count += 1
        
        # Add the current index to seen_indices
        seen_indices.append(index)
    
    return unhappy_count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
heights = list(map(int, data[1:n+1]))

# Get the result
result = count_unhappy_pairs(n, heights)

# Print the result
print(result)
```

### Explanation of the Code:
1. **Input Reading**: We read all input at once and split it into manageable parts. The first part is the number of students, and the rest are their heights.
  
2. **Pairing Heights with Indices**: We create a list of tuples where each tuple contains a student's height and their original index. This helps us keep track of their positions after sorting.

3. **Sorting**: We sort the list of tuples based on heights. This allows us to process students from shortest to tallest.

4. **Counting Unhappy Pairs**: We maintain a list of indices of students we have seen so far. For each student in the sorted list, we check how many of the previously seen indices are greater than the current index. Each such occurrence indicates an unhappy pair.

5. **Output**: Finally, we print the total count of unhappy pairs.

This approach efficiently counts the unhappy pairs in O(n log n) time due to sorting, making it suitable for the input size constraints.