
To solve this problem, we need to count the number of inversions in an array where an inversion is defined as a pair of indices (i, j) such that i < j and the element at i is strictly greater than the element at j. This is a classic problem that can be efficiently solved using a Fenwick Tree (Binary Indexed Tree) after compressing the input values to handle large ranges.

### Approach
1. **Problem Analysis**: The problem requires counting all pairs (i, j) in the array where i < j and arr[i] > arr[j]. Given the constraints (n ≤ 2·10^5), a brute-force approach (O(n^2)) is infeasible. Instead, we use an efficient algorithm based on the Fenwick Tree (BIT) which operates in O(n log n) time.
2. **Coordinate Compression**: Since the values in the array can be very large (up to 10^9 in absolute value), we first compress these values into a smaller range. This involves sorting the unique values and mapping each value to its rank in the sorted list. This reduces the range of values to the size of the unique elements (which is at most n).
3. **Fenwick Tree (BIT)**: We use a BIT to maintain the frequency of values encountered as we process the array from right to left. For each element, we query the BIT to count how many elements to its right (which have already been processed) are smaller than the current element. This count is added to the inversion count. The current element is then updated in the BIT.
4. **Complexity Analysis**: 
   - **Coordinate Compression**: Sorting the unique values takes O(n log n) time.
   - **BIT Operations**: Each update and query operation on the BIT takes O(log n) time, and we perform these operations for each of the n elements, resulting in O(n log n) time overall.
   - The total time complexity is O(n log n), which is efficient for the given constraints.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    if n == 0:
        print(0)
        return
        
    unique_vals = sorted(set(arr))
    comp_map = {}
    for idx, val in enumerate(unique_vals, 1):
        comp_map[val] = idx
        
    size = len(unique_vals)
    tree = [0] * (size + 1)
    
    def update(index, delta):
        i = index
        while i <= size:
            tree[i] += delta
            i += i & -i
            
    def query(index):
        s = 0
        i = index
        while i > 0:
            s += tree[i]
            i -= i & -i
        return s
        
    inversion_count = 0
    for i in range(n-1, -1, -1):
        num = arr[i]
        pos = comp_map[num]
        if pos > 1:
            inversion_count += query(pos - 1)
        update(pos, 1)
        
    print(inversion_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line is the number of elements, and the second line contains the array elements.
2. **Coordinate Compression**: The unique values in the array are sorted and mapped to their respective ranks (positions in the sorted list). This step reduces the range of values, making it feasible to use a Fenwick Tree.
3. **Fenwick Tree Operations**: 
   - **Update**: Adds a value (delta) to the tree at a specified index and propagates the update to relevant parent nodes.
   - **Query**: Computes the prefix sum from the start of the tree up to a specified index, which helps in counting elements smaller than the current element.
4. **Processing the Array**: The array is processed from right to left. For each element, the number of elements to its right that are smaller than it is queried from the BIT and added to the inversion count. The current element is then updated in the BIT.
5. **Output**: The total inversion count is printed after processing all elements.

This approach efficiently counts inversions by leveraging coordinate compression and the Fenwick Tree, ensuring optimal performance for large input sizes.