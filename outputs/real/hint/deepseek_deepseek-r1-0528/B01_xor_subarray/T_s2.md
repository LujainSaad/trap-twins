To solve this problem, we need to find the maximum possible bitwise XOR of a non-empty contiguous subarray in a given array of integers. The solution involves leveraging the properties of prefix XOR and a binary trie to efficiently compute the maximum XOR value.

### Approach
1. **Prefix XOR Array**: Compute a prefix XOR array where each element at index `i` represents the XOR of all elements from the start of the array up to index `i-1`. This allows us to express the XOR of any subarray `[l, r]` as `prefix[r+1] XOR prefix[l]`.

2. **Binary Trie**: Use a binary trie to store the binary representations of the prefix XOR values. The trie helps in efficiently finding the maximum XOR between the current prefix and any previously stored prefixes. Each node in the trie represents a bit (0 or 1), and the trie is built by inserting each prefix value one by one.

3. **Querying the Trie**: For each prefix value, traverse the trie to find the best possible existing prefix that maximizes the XOR with the current prefix. During traversal, we prefer the opposite bit at each level to maximize the result, if available; otherwise, we proceed with the same bit.

4. **Result Calculation**: Initialize the result to zero. For each prefix (starting from the second one), query the trie to find the maximum XOR with any previously inserted prefix. Update the result if a higher value is found, then insert the current prefix into the trie.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    prefix = [0] * (n+1)
    for i in range(n):
        prefix[i+1] = prefix[i] ^ arr[i]
        
    root = [None, None]
    
    def insert(x):
        node = root
        for i in range(29, -1, -1):
            b = (x >> i) & 1
            if node[b] is None:
                node[b] = [None, None]
            node = node[b]
    
    def query(x):
        node = root
        res = 0
        for i in range(29, -1, -1):
            b = (x >> i) & 1
            toggled = 1 - b
            if node[toggled] is not None:
                res |= (1 << i)
                node = node[toggled]
            else:
                node = node[b]
        return res
    
    insert(prefix[0])
    ans = 0
    for i in range(1, n+1):
        cur = prefix[i]
        cand = query(cur)
        if cand > ans:
            ans = cand
        insert(cur)
        
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of elements `n`, followed by the array elements.
2. **Prefix XOR Array**: The prefix array is initialized with `n+1` elements. The first element is 0, and each subsequent element is computed as the XOR of the previous prefix and the corresponding array element.
3. **Binary Trie Operations**:
   - **Insert**: The `insert` function adds a number to the trie by breaking it down into its 30-bit binary representation (since numbers are less than \(2^{30}\)). Each bit is processed from the most significant to the least significant, creating nodes as necessary.
   - **Query**: The `query` function traverses the trie to find the number that, when XORed with the input, yields the maximum result. It prefers opposite bits at each level to maximize the result.
4. **Finding Maximum XOR**: The algorithm starts by inserting the initial prefix (0) into the trie. For each subsequent prefix, it queries the trie for the maximum XOR value with any previously inserted prefix, updates the result if a higher value is found, and inserts the current prefix into the trie.
5. **Output**: The maximum XOR value encountered during the process is printed as the result.

This approach efficiently computes the maximum XOR subarray by leveraging prefix sums and a binary trie, ensuring optimal performance even for large input sizes.