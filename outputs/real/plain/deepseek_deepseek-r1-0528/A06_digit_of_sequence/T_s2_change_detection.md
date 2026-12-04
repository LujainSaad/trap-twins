This problem is a well-known classic called the **"Nth Digit"** problem (e.g., LeetCode Problem #400). The core task—finding the nth digit in an infinite sequence formed by concatenating positive integers—is identical to the classic version.

### Key Differences in This Version:
1. **Input Constraint**:  
   - Classic: Typically \(1 \leq n \leq 2^{31}-1\) (≈2.1e9)  
   - This version: \(1 \leq n \leq 10^{18}\) (much larger)  

2. **Edge Case Handling**:  
   - The example input `11` → output `0` explicitly confirms that **multi-digit numbers** (like "10") contribute multiple digits to the sequence, including `0` as a valid digit. This aligns with the classic problem but emphasizes verifying digit extraction logic for numbers ≥10.

### Solution Code
```python
def main():
    n = int(input().strip())
    
    d = 1
    start = 1
    count = 9
    
    while n > d * count:
        n -= d * count
        d += 1
        start *= 10
        count *= 10
        
    passed = (n - 1) // d
    num = start + passed
    digit_index = (n - 1) % d
    s = str(num)
    print(s[digit_index])

if __name__ == "__main__":
    main()
```

### Algorithm Breakdown:
1. **Identify Digit Group**:  
   - Numbers are grouped by digit length (1-digit: 1-9, 2-digit: 10-99, etc.).  
   - Subtract total digits of each group from `n` until `n` falls within the current group.

2. **Locate the Number**:  
   - After determining the group (digit length `d`), compute the specific number containing the nth digit:  
     `number = start + (n - 1) // d`.

3. **Extract the Digit**:  
   - Convert the number to a string and return the digit at position `(n - 1) % d`.

### Efficiency:
- The loop runs in \(O(\log_{10} n)\) time (e.g., ≤20 iterations for \(n \leq 10^{18}\)).  
- Handles the larger constraint by avoiding brute-force string construction.