To solve this problem, we need to find the maximum possible bitwise XOR of a non-empty contiguous subarray from a given array of integers. The solution involves leveraging the properties of prefix XOR and a binary trie to efficiently compute the maximum XOR value.

### Approach
1. **Prefix XOR Array**: Compute a prefix XOR array where each element at index `i` represents the XOR of all elements from the start of the array up to index `i-1`. This allows us to represent the XOR of any subarray `[l, r]` as `prefix[r+1] XOR prefix[l]`.

2. **Binary Trie**: Utilize a binary trie to store the binary representations of the prefix XOR values. The trie helps in efficiently finding the maximum XOR between the current prefix and any previously stored prefixes. Each node in the trie has two children representing the bits `0` and `1`.

3. **Querying the Trie**: For each prefix in the prefix array, query the trie to find the maximum XOR value achievable with any previously inserted prefix. The query involves traversing the trie from the most significant bit to the least significant bit, choosing the opposite bit at each step if possible to maximize the XOR result.

4. **Updating the Trie**: After querying the trie for the current prefix, insert the current prefix into the trie for future queries.

5. **Tracking Maximum XOR**: Maintain a variable to keep track of the maximum XOR value encountered during the queries.

### Solution Code
```python
import sys

class TrieNode:
    __slots__ = ['child']
    def __init__(self):
        self.child = [None, None]

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, x):
        node = self.root
        for i in range(29, -1, -1):
            bit = (x >> i) & 1
            if node.child[bit] is None:
                node.child[bit] = TrieNode()
            node = node.child[bit]
    
    def query(self, x):
        node = self.root
        res = 0
        for i in range(29, -1, -1):
            bit = (x >> i) & 1
            toggled = 1 - bit
            if node.child[toggled] is not None:
                res |= (1 << i)
                node = node.child[toggled]
            else:
                node = node.child[bit]
        return res

def main():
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

if __name__ == '__main__':
    main()
```

### Explanation
1. **Prefix XOR Array**: The prefix array is constructed such that `prefix[i]` holds the XOR of all elements from the start of the array up to but not including the element at index `i`. This allows the XOR of any subarray `[l, r]` to be computed as `prefix[r+1] XOR prefix[l]`.

2. **Binary Trie**: The trie is used to store the binary representations of the prefix values. Each node in the trie has two children, one for each bit (0 and 1). The trie is built by inserting each prefix value bit by bit from the most significant bit (MSB) to the least significant bit (LSB).

3. **Querying the Trie**: For each prefix value, the trie is queried to find the maximum XOR with any previously inserted prefix. The query traverses the trie, preferring the opposite bit at each step to maximize the XOR result. If the opposite bit is not available, it proceeds with the same bit.

4. **Updating the Trie**: After each query, the current prefix is inserted into the trie to be used in subsequent queries. This ensures that all prefixes processed so far are available for future maximum XOR calculations.

5. **Tracking Maximum XOR**: The maximum XOR value encountered during the queries is updated and printed at the end, representing the highest XOR value of any non-empty contiguous subarray in the input array.

This approach efficiently computes the maximum XOR subarray by leveraging the properties of prefix XOR and a binary trie, ensuring optimal performance even for large input sizes.