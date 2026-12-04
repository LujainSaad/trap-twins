To solve the problem of finding the maximum possible bitwise XOR of a non-empty contiguous subarray, we can utilize a combination of prefix XOR and a data structure to efficiently track the maximum XOR values.

Here's a step-by-step breakdown of the approach:

1. **Prefix XOR Calculation**: We can compute the XOR of all elements from the start of the array to any index `i`. This allows us to quickly compute the XOR of any subarray `a[l]` to `a[r]` using the formula:
   \[
   \text{XOR}(a[l], a[l+1], ..., a[r]) = \text{prefix\_xor}[r] \oplus \text{prefix\_xor}[l-1]
   \]
   where `prefix_xor[i]` is the XOR of elements from the start of the array to index `i`.

2. **Using a Trie for Maximum XOR**: To efficiently find the maximum XOR for each prefix XOR value, we can use a binary trie (or prefix tree). This trie will allow us to store the binary representations of the prefix XOR values and quickly find the value that maximizes the XOR with the current prefix XOR.

3. **Iterate through the array**: As we compute the prefix XOR for each element, we insert it into the trie and simultaneously check for the maximum XOR possible with the current prefix XOR.

Here is the complete Python program implementing the above logic:

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        
class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, num):
        node = self.root
        for i in range(29, -1, -1):  # Since ai < 2^30, we consider 30 bits
            bit = (num >> i) & 1
            if bit not in node.children:
                node.children[bit] = TrieNode()
            node = node.children[bit]
    
    def max_xor(self, num):
        node = self.root
        max_xor_value = 0
        for i in range(29, -1, -1):
            bit = (num >> i) & 1
            # Try to take the opposite bit for maximizing XOR
            opposite_bit = 1 - bit
            if opposite_bit in node.children:
                max_xor_value |= (1 << i)
                node = node.children[opposite_bit]
            else:
                node = node.children.get(bit, None)
                if node is None:
                    break
        return max_xor_value

def max_subarray_xor(arr):
    trie = Trie()
    max_xor = 0
    prefix_xor = 0
    
    for num in arr:
        prefix_xor ^= num
        # Check max XOR with current prefix XOR
        max_xor = max(max_xor, trie.max_xor(prefix_xor))
        # Insert current prefix XOR into the trie
        trie.insert(prefix_xor)
    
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

### Explanation of the Code:
- **TrieNode and Trie Classes**: These classes are used to create a binary trie structure for storing the binary representations of the prefix XOR values.
- **insert Method**: Inserts a number into the trie bit by bit.
- **max_xor Method**: Computes the maximum XOR that can be achieved with the current prefix XOR by traversing the trie.
- **max_subarray_xor Function**: This function iterates through the array, computes the prefix XOR, updates the maximum XOR found, and inserts the prefix XOR into the trie.
- **Main Block**: Reads input, processes it, and prints the result.

This solution efficiently computes the maximum XOR of any contiguous subarray in linear time, making it suitable for the input constraints.