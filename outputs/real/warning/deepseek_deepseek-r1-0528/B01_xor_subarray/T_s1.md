To solve this problem, we need to find the maximum possible bitwise XOR of a non-empty contiguous subarray from a given array of integers. The solution involves leveraging the properties of prefix XOR arrays and a binary trie data structure to efficiently compute the maximum XOR value.

### Approach
1. **Prefix XOR Array**: Compute the prefix XOR array where each element at index `i` represents the XOR of all elements from the start of the array up to, but not including, the current element. This allows the XOR of any subarray `[l, r]` to be expressed as `prefix[r] XOR prefix[l]`.

2. **Binary Trie**: Utilize a binary trie to store the binary representations of the prefix XOR values. The trie helps in efficiently finding the maximum XOR between the current prefix and any previously stored prefixes by traversing the trie and selecting paths that maximize the XOR result.

3. **Query and Insert Operations**: For each prefix in the array:
   - **Query**: Find the maximum XOR value between the current prefix and any prefix already stored in the trie. This involves traversing the trie and choosing paths that set the highest possible bits in the result.
   - **Insert**: After processing the current prefix, insert it into the trie for future queries.

4. **Result Tracking**: Maintain a running maximum of the XOR values obtained during the queries to determine the final result.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    
    prefix = [0] * (n+1)
    for i in range(1, n+1):
        prefix[i] = prefix[i-1] ^ a[i-1]
    
    MAX_BITS = 31
    trie = [-1, -1]
    
    def insert(x):
        node = 0
        for i in range(MAX_BITS-1, -1, -1):
            b = (x >> i) & 1
            idx = 2 * node + b
            if trie[idx] == -1:
                new_node_index = len(trie) // 2
                trie.extend([-1, -1])
                trie[idx] = new_node_index
            node = trie[idx]
    
    def query(x):
        node = 0
        res = 0
        for i in range(MAX_BITS-1, -1, -1):
            b = (x >> i) & 1
            desired = 1 - b
            idx_desired = 2 * node + desired
            if trie[idx_desired] != -1:
                res |= (1 << i)
                node = trie[idx_desired]
            else:
                node = trie[2*node + b]
        return res
    
    insert(prefix[0])
    max_xor = 0
    for i in range(1, n+1):
        current = prefix[i]
        candidate = query(current)
        if candidate > max_xor:
            max_xor = candidate
        insert(current)
    
    print(max_xor)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read and parsed into the number of elements `n` and the array `a`.
2. **Prefix XOR Array**: The prefix array is computed such that `prefix[i]` holds the XOR of all elements from the start of the array up to index `i-1`.
3. **Binary Trie Initialization**: The trie is initialized with a root node represented by two placeholder values (`-1, -1`).
4. **Insert Operation**: The `insert` function processes each bit of a number from the most significant bit (MSB) to the least significant bit (LSB), creating new nodes in the trie as needed.
5. **Query Operation**: The `query` function traverses the trie to find the number that, when XORed with the current prefix, yields the maximum result. It prioritizes paths that set higher bits in the result.
6. **Processing Prefixes**: For each prefix in the array, the maximum XOR with any previously inserted prefix is computed and the current maximum is updated. The current prefix is then inserted into the trie.
7. **Output Result**: The highest XOR value encountered during processing is printed as the result.

This approach efficiently computes the maximum XOR subarray by leveraging the properties of prefix arrays and a binary trie, ensuring optimal performance even for large input sizes.