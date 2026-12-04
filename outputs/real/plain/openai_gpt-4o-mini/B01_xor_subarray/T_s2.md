Here's a complete Python program that solves the problem of finding the maximum possible bitwise XOR of a non-empty contiguous subarray. The program uses a combination of prefix XOR and a Trie data structure to efficiently compute the maximum XOR.

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        
class Trie:
    def __init__(self):
        self.root = TrieNode()
        
    def insert(self, number):
        node = self.root
        for i in range(29, -1, -1):  # We consider bits from 29 down to 0
            bit = (number >> i) & 1
            if bit not in node.children:
                node.children[bit] = TrieNode()
            node = node.children[bit]
    
    def max_xor(self, number):
        node = self.root
        max_xor_value = 0
        for i in range(29, -1, -1):
            bit = (number >> i) & 1
            # Try to take the opposite bit for maximum XOR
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
    current_xor = 0
    
    for num in arr:
        current_xor ^= num
        # Insert the current prefix XOR into the Trie
        trie.insert(current_xor)
        # Calculate the maximum XOR with the current prefix XOR
        max_xor = max(max_xor, trie.max_xor(current_xor))
    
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

1. **TrieNode and Trie Classes**: 
   - `TrieNode` represents a node in the Trie, which can have children for each bit (0 or 1).
   - `Trie` class provides methods to insert numbers and to find the maximum XOR for a given number.

2. **max_subarray_xor Function**:
   - This function computes the maximum XOR of any contiguous subarray.
   - It maintains a running `current_xor` which is the XOR of all elements from the start of the array up to the current index.
   - For each `current_xor`, it inserts it into the Trie and checks for the maximum XOR possible with the current prefix XOR.

3. **Main Execution**:
   - The program reads input, processes it, and prints the result.

### Complexity:
- The time complexity is O(n * 30) which simplifies to O(n) since we are only dealing with 30 bits (for numbers less than \(2^{30}\)).
- The space complexity is also O(n) in the worst case due to the Trie structure. 

This implementation efficiently finds the maximum XOR of any contiguous subarray in the given constraints.