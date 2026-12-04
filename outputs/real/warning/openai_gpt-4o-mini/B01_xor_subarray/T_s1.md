To solve the problem of finding the maximum possible bitwise XOR of a non-empty contiguous subarray, we can utilize a combination of prefix XOR and a data structure called a Trie (or prefix tree). This approach allows us to efficiently compute the maximum XOR for each prefix of the array.

### Explanation of the Approach:

1. **Prefix XOR Calculation**: 
   - We maintain a running XOR value as we iterate through the array. The XOR of any subarray can be derived from the prefix XOR values.
   - For a subarray from index `i` to `j`, the XOR can be computed as:
     \[
     \text{XOR}(a[i] \ldots a[j]) = \text{prefix\_xor}[j] \oplus \text{prefix\_xor}[i-1]
     \]
   - This means if we know the prefix XOR up to `j`, we can compute the XOR for any subarray ending at `j` by XORing it with previous prefix values.

2. **Using a Trie for Maximum XOR**:
   - We can insert the prefix XOR values into a Trie. Each bit of the number can be represented in the Trie, allowing us to efficiently query for the maximum XOR that can be formed with the current prefix XOR.
   - For each prefix XOR, we will try to find the best possible XOR by traversing the Trie and choosing paths that maximize the XOR result.

3. **Complexity**:
   - The overall complexity of this approach is O(n * 30) since we are inserting and querying each prefix XOR in a Trie of depth 30 (due to the constraint \(0 \leq a_i < 2^{30}\)).

Here is the complete Python program implementing this approach:

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        
class Trie:
    def __init__(self):
        self.root = TrieNode()
        
    def insert(self, num):
        node = self.root
        for i in range(29, -1, -1):  # 30 bits for numbers < 2^30
            bit = (num >> i) & 1
            if bit not in node.children:
                node.children[bit] = TrieNode()
            node = node.children[bit]
    
    def max_xor(self, num):
        node = self.root
        max_xor_value = 0
        for i in range(29, -1, -1):
            bit = (num >> i) & 1
            # Try to take the opposite bit for maximum XOR
            opposite_bit = 1 - bit
            if opposite_bit in node.children:
                max_xor_value |= (1 << i)  # Set the i-th bit
                node = node.children[opposite_bit]
            else:
                node = node.children[bit]
        return max_xor_value

def max_subarray_xor(arr):
    trie = Trie()
    max_xor = 0
    prefix_xor = 0
    
    for num in arr:
        prefix_xor ^= num
        # Insert the current prefix XOR into the Trie
        trie.insert(prefix_xor)
        # Calculate the maximum XOR with the current prefix XOR
        max_xor = max(max_xor, trie.max_xor(prefix_xor))
    
    return max_xor

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = max_subarray_xor(arr)
    print(result)
```

### How to Use:
- The program reads input directly from standard input, which is suitable for competitive programming environments.
- It processes the input, computes the maximum XOR of any contiguous subarray, and prints the result. 

This solution efficiently handles the constraints provided, ensuring that it runs within acceptable limits for the maximum input sizes.