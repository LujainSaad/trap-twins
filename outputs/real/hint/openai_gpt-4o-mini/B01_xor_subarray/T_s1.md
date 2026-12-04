To solve the problem of finding the maximum possible bitwise XOR of a non-empty contiguous subarray, we can utilize a combination of prefix XOR and a trie data structure to efficiently compute the maximum XOR for each prefix.

Here's a step-by-step breakdown of the approach:

1. **Prefix XOR Calculation**: We maintain a running XOR value as we iterate through the array. The XOR of any subarray can be derived from the prefix XOR values.

2. **Using a Trie for Maximum XOR**: We can use a binary trie (or prefix tree) to store the binary representations of the prefix XOR values. This allows us to efficiently query for the maximum XOR that can be formed with the current prefix XOR.

3. **Iterate and Update**: For each element in the array, we update our prefix XOR and use the trie to find the maximum XOR that can be achieved with the current prefix XOR.

Here's the complete Python program implementing this approach:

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
        max_xor = 0
        for i in range(29, -1, -1):
            bit = (num >> i) & 1
            # Try to take the opposite bit for maximum XOR
            opposite_bit = 1 - bit
            if opposite_bit in node.children:
                max_xor |= (1 << i)
                node = node.children[opposite_bit]
            else:
                node = node.children.get(bit, node)
        return max_xor

def max_subarray_xor(arr):
    trie = Trie()
    max_xor = 0
    prefix_xor = 0
    
    for num in arr:
        prefix_xor ^= num
        # Check the maximum XOR with the current prefix XOR
        max_xor = max(max_xor, trie.max_xor(prefix_xor))
        # Insert the current prefix XOR into the trie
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
- **TrieNode and Trie Classes**: These classes are used to create a binary trie. Each node can have two children (for bit 0 and bit 1).
- **insert Method**: This method inserts a number into the trie by adding its bits from the most significant to the least significant.
- **max_xor Method**: This method computes the maximum XOR that can be achieved with the current number by traversing the trie.
- **max_subarray_xor Function**: This function iterates through the array, updating the prefix XOR and using the trie to find the maximum XOR for each prefix.
- **Main Block**: This part reads input, processes the array, and prints the result.

### Complexity:
- **Time Complexity**: O(n), where n is the number of elements in the array. Each insertion and query in the trie takes O(30) time, which is constant.
- **Space Complexity**: O(n) in the worst case for the trie, depending on the number of unique prefixes.

This solution efficiently computes the maximum XOR of any contiguous subarray in the given constraints.