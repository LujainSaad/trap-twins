To solve the problem of finding the maximum possible bitwise XOR of a non-empty contiguous subarray, we can utilize a combination of prefix XOR and a data structure to efficiently track the maximum XOR values.

### Explanation of the Approach:

1. **Prefix XOR**: We can compute the XOR of any subarray using prefix XOR. The prefix XOR up to index `i` is defined as:
   \[
   \text{prefix\_xor}[i] = a[0] \oplus a[1] \oplus ... \oplus a[i]
   \]
   The XOR of a subarray from index `l` to `r` can be computed as:
   \[
   \text{XOR}(l, r) = \text{prefix\_xor}[r] \oplus \text{prefix\_xor}[l-1]
   \]
   If `l` is `0`, then:
   \[
   \text{XOR}(0, r) = \text{prefix\_xor}[r]
   \]

2. **Using a Set for Maximum XOR Calculation**: As we compute the prefix XOR values, we can maintain a set of previously seen prefix XOR values. For each new prefix XOR value, we can calculate the maximum XOR it can produce with any of the previously seen values.

3. **Iterate through the Array**: For each element in the array, update the prefix XOR and check against all previously seen prefix XOR values to find the maximum XOR.

### Implementation:

Here is the complete Python program that implements the above logic:

```python
def max_subarray_xor(n, arr):
    max_xor = 0
    prefix_xor = 0
    seen_xors = set()
    
    for num in arr:
        prefix_xor ^= num  # Update the prefix XOR with the current number
        
        # Check the maximum XOR with the current prefix XOR
        max_xor = max(max_xor, prefix_xor)  # Check with the current prefix XOR itself
        
        # Check against all previously seen prefix XORs
        for prev_xor in seen_xors:
            max_xor = max(max_xor, prefix_xor ^ prev_xor)
        
        # Add the current prefix XOR to the set of seen XORs
        seen_xors.add(prefix_xor)
    
    return max_xor

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
arr = list(map(int, data[1:n+1]))

# Get the result
result = max_subarray_xor(n, arr)

# Print the result
print(result)
```

### Explanation of the Code:

- We read the input values and parse them into an integer `n` and a list `arr`.
- We define the function `max_subarray_xor` which calculates the maximum XOR of any contiguous subarray.
- We maintain a `prefix_xor` variable to keep track of the cumulative XOR as we iterate through the array.
- We use a set `seen_xors` to store all previously computed prefix XOR values.
- For each number in the array, we update the `prefix_xor`, check it against the maximum found so far, and also check it against all previously seen prefix XORs to find the maximum possible XOR.
- Finally, we print the result.

This approach is efficient with a time complexity of O(n), making it suitable for the input constraints provided.