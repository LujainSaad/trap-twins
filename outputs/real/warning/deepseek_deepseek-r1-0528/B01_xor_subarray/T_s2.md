To solve this problem, we need to find the maximum possible bitwise XOR of a non-empty contiguous subarray from a given array of integers. The solution involves leveraging the properties of prefix XOR and a binary trie to efficiently compute the maximum XOR value without resorting to a brute-force approach.

### Approach
1. **Prefix XOR Array**: Compute a prefix XOR array where each element at index `i` represents the XOR of all elements from the start of the array up to index `i-1`. This allows us to represent the XOR of any subarray `[l, r]` as `prefix[r+1] XOR prefix[l]`.

2. **Binary Trie**: Construct a binary trie to store the binary representations of the prefix XOR values. The trie helps in efficiently finding the maximum XOR between the current prefix and any previously inserted prefixes. Each node in the trie has two children, representing bits 0 and 1.

3. **Querying the Trie**: For each prefix in the prefix array (starting from the second element), query the trie to find the maximum XOR value achievable with any previously inserted prefix. The query involves traversing the trie bit by bit, choosing the opposite bit if possible to maximize the XOR result.

4. **Updating the Trie and Result**: After querying the trie for the current prefix, insert the current prefix into the trie for future queries. Update the global maximum XOR value if the current query result is greater.

### Solution Code
```python
import sys

class TrieNode:
    __slots__ = ['children']
    def __init__(self):
        self.children = [None, None]

def insert(root, num):
    node = root
    for i in range(29, -1, -1):
        bit = (num >> i) & 1
        if node.children[bit] is None:
            node.children[bit] = TrieNode()
        node = node.children[bit]

def query(root, num):
    node = root
    max_val = 0
    for i in range(29, -1, -1):
        bit = (num >> i) & 1
        desired = 1 - bit
        if node.children[desired] is not None:
            max_val |= (1 << i)
            node = node.children[desired]
        else:
            node = node.children[bit]
    return max_val

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    prefix = [0] * (n+1)
    for i in range(n):
        prefix[i+1] = prefix[i] ^ arr[i]
        
    root = TrieNode()
    insert(root, prefix[0])
    ans = 0
    for j in range(1, n+1):
        current_xor = query(root, prefix[j])
        if current_xor > ans:
            ans = current_xor
        insert(root, prefix[j])
        
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Prefix XOR Array**: The prefix array is initialized with `prefix[0] = 0`. For each subsequent element in the input array, `prefix[i]` is computed as `prefix[i-1] XOR arr[i-1]`. This allows any subarray `[l, r]` to be represented as `prefix[r+1] XOR prefix[l]`.

2. **Binary Trie**: The trie is built using `TrieNode` classes, each containing two children for bits 0 and 1. The `insert` function adds a number to the trie by processing each bit from the most significant to the least significant, creating nodes as necessary.

3. **Querying the Trie**: The `query` function traverses the trie for a given number, attempting to take the opposite bit at each step to maximize the XOR result. If the opposite bit is not available, it proceeds with the same bit.

4. **Efficiency**: The algorithm processes each element in the prefix array once for insertion and once for querying, each operation taking O(30) time per element due to the fixed bit length. Thus, the overall complexity is O(n * 30) = O(n), which is efficient for the given constraints (n ≤ 2·10^5).

This approach efficiently computes the maximum XOR subarray by leveraging prefix sums and a binary trie, avoiding the O(n^2) complexity of a brute-force solution.