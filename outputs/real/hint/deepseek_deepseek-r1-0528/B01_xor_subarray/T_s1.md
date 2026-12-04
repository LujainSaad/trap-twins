To solve this problem, we need to find the maximum possible bitwise XOR of a non-empty contiguous subarray in a given array of integers. The solution involves leveraging the properties of prefix XOR arrays and a trie data structure to efficiently compute the maximum XOR value.

### Approach
1. **Prefix XOR Array**: Compute a prefix XOR array where each element at index `i` represents the XOR of all elements from the start of the array up to, but not including, the element at index `i`. This allows us to represent the XOR of any subarray `[l, r]` as `prefix[r+1] XOR prefix[l]`.

2. **Trie Data Structure**: Use a trie to store the binary representations of the prefix XOR values encountered so far. The trie helps in efficiently querying the maximum XOR value between the current prefix and any previously stored prefixes.

3. **Querying Maximum XOR**: For each prefix value in the array, query the trie to find the maximum XOR value achievable with any previously stored prefix. This involves traversing the trie bit by bit (from the most significant bit to the least significant bit) and choosing the path that maximizes the XOR result.

4. **Updating the Trie**: After querying, insert the current prefix value into the trie for future queries.

### Solution Code
```python
BITS = 30

class TrieNode:
    def __init__(self):
        self.child = [None, None]

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, num):
        node = self.root
        for i in range(BITS-1, -1, -1):
            bit = (num >> i) & 1
            if node.child[bit] is None:
                node.child[bit] = TrieNode()
            node = node.child[bit]
    
    def query(self, num):
        node = self.root
        xor_val = 0
        for i in range(BITS-1, -1, -1):
            bit = (num >> i) & 1
            toggled_bit = 1 - bit
            if node.child[toggled_bit] is not None:
                xor_val |= (1 << i)
                node = node.child[toggled_bit]
            else:
                node = node.child[bit]
        return xor_val

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    prefix = [0] * (n+1)
    for i in range(1, n+1):
        prefix[i] = prefix[i-1] ^ arr[i-1]
    
    trie = Trie()
    trie.insert(0)
    
    max_xor = 0
    for i in range(1, n+1):
        current_xor = trie.query(prefix[i])
        if current_xor > max_xor:
            max_xor = current_xor
        trie.insert(prefix[i])
    
    print(max_xor)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Prefix XOR Array Calculation**: The prefix array is constructed such that `prefix[i]` holds the XOR of all elements from the start of the array up to the (i-1)th element. This allows the XOR of any subarray `[l, r]` to be computed as `prefix[r+1] XOR prefix[l]`.

2. **Trie Initialization**: The trie is initialized with a root node. Each node in the trie has two children representing the bits 0 and 1.

3. **Insertion into Trie**: For each prefix value, starting from the most significant bit (MSB) to the least significant bit (LSB), the bits of the number are traversed. If a child node for the current bit does not exist, it is created. The traversal continues until all bits are processed.

4. **Querying Maximum XOR**: For each prefix value, the trie is queried to find the maximum XOR value with any previously inserted prefix. The query traverses the trie from the MSB to LSB, choosing the opposite bit if available (to maximize XOR) or the same bit otherwise. The result is built by setting bits where the opposite bit was chosen.

5. **Result Calculation**: The maximum XOR value encountered during the traversal of all prefix values is printed as the result.

This approach efficiently computes the maximum XOR subarray by leveraging the properties of prefix arrays and a trie for optimal querying, ensuring a time complexity of O(n * BITS), where BITS is the number of bits used to represent the numbers (30 in this case). This is efficient for large input sizes up to 200,000 elements.