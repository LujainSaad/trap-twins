Yes, this problem is closely related to the well-known problem often referred to as the "Digit in the Infinite Sequence of Natural Numbers" or "Finding the k-th digit in the concatenated sequence of natural numbers." 

### Similarities:
1. **Concept**: Both problems involve finding a specific digit in an infinitely concatenated sequence of natural numbers (1, 2, 3, ...).
2. **Mathematical Approach**: Both require an understanding of how many digits are contributed by numbers of varying lengths (1-digit, 2-digit, etc.) and involve calculating ranges to locate the desired digit efficiently.

### Differences:
1. **Input Constraints**: 
   - In the classic version, the input is often limited to smaller values (e.g., \( k \) might be constrained to a few million or billion), while this version allows \( n \) to be as large as \( 10^{18} \), necessitating a more efficient approach to avoid generating large sequences.
   
2. **Output Requirements**: 
   - The classic problem might ask for the digit at position \( k \) directly, while this version explicitly states that positions start at 1, which is a minor detail but important for implementation.
   
3. **Specificity of the Problem**: 
   - This version is framed as "Endless Number," emphasizing the continuous nature of the sequence and the challenge of finding a digit in an infinite context, whereas classic problems might not emphasize the "endless" aspect as strongly.

4. **Potential Variations**: 
   - Some versions of the problem might ask for a sum of digits or a count of certain digits, while this version is strictly about finding a single digit at a specific position.

Overall, while the core concept is similar, the differences in constraints and framing make this version unique and require careful consideration in terms of efficiency and implementation.