To solve the problem of finding the maximum possible bitwise XOR of a non-empty contiguous subarray, we can utilize a combination of prefix XOR and a data structure that allows us to efficiently track the maximum XOR we can achieve with the current prefix.

### Approach:

1. **Prefix XOR Calculation**: We will maintain a running XOR of the elements as we iterate through the array. The prefix XOR up to index `i` is defined as `prefix[i] = a[0] ⊕ a[1] ⊕ ... ⊕ a[i]`.

2. **Using a Trie for Maximum XOR**: To efficiently find the maximum XOR of any subarray that ends at the current index, we can use a binary trie (or prefix tree). This trie will store the binary representations of the prefix XORs we have seen so far. For each new prefix XOR, we can query the trie to find the maximum XOR we can achieve with any previously seen prefix XOR.

3. **Iterate Through the Array**: For each element in the array, we:
   - Update the current prefix XOR.
   - Query the trie to find the maximum XOR that can be formed with the current prefix XOR.
   - Insert the current prefix XOR into the trie for future queries.

4. **Output the Result**: After processing all elements, the maximum XOR found during the iterations will be our answer.

Here's the complete Python code implementing this approach:

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0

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
            node.count += 1
    
    def max_xor(self, num):
        node = self.root
        max_xor = 0
        for i in range(29, -1, -1):
            bit = (num >> i) & 1
            # Try to take the opposite bit for maximum XOR
            opposite_bit = 1 - bit
            if opposite_bit in node.children:
                max_xor |= (1 << i)
                node = node.children[opposite_bit]
            else:
                node = node.children[bit]
        return max_xor

def max_subarray_xor(arr):
    trie = Trie()
    max_xor = 0
    prefix_xor = 0
    
    for num in arr:
        prefix_xor ^= num
        max_xor = max(max_xor, trie.max_xor(prefix_xor))
        trie.insert(prefix_xor)
    
    return max_xor

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
arr = list(map(int, data[1:n+1]))

# Get the result
result = max_subarray_xor(arr)

# Print the result
print(result)
```

### Explanation of the Code:
- We define a `TrieNode` class to represent each node in the trie and a `Trie` class to manage the insertion and querying of prefix XORs.
- The `insert` method adds a number to the trie, while the `max_xor` method computes the maximum XOR possible with the current prefix XOR.
- The `max_subarray_xor` function iterates through the input array, updating the prefix XOR and querying the trie for the maximum XOR at each step.
- Finally, we read the input, call the function, and print the result.

This solution is efficient and works within the constraints provided, ensuring that we can handle the maximum input sizes effectively.