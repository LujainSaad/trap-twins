Yes, this problem is closely related to a well-known problem often referred to as the "Digit Counting Problem" or "Digit Position Problem." In this classic problem, the goal is typically to find the k-th digit in the sequence of concatenated positive integers, similar to how we are tasked with finding the n-th digit in this problem.

### Similarities:
1. **Concatenated Sequence**: Both problems involve the sequence of positive integers concatenated together (e.g., "123456789101112...").
2. **Finding a Specific Digit**: Both problems require identifying a specific digit at a given position in this infinite sequence.

### Differences:
1. **Input Constraints**: 
   - In the classic version, the input might be constrained to smaller values (e.g., k ≤ 10^9 or similar), while in this version, the input can be as large as n ≤ 10^18, which requires a more efficient algorithm to avoid generating the entire sequence.
   
2. **Positioning**: 
   - The classic problem may sometimes use 0-based indexing (where the first digit is at position 0), while this problem specifies 1-based indexing (where the first digit is at position 1). This affects how we calculate the offsets when determining which digit to extract.

3. **Output Format**: 
   - The output requirements may vary slightly in terms of formatting or additional constraints, but in this case, both simply require printing the digit found.

4. **Complexity of Calculation**: 
   - The problem at hand requires a more nuanced approach to efficiently calculate the digit position without generating large parts of the sequence, especially given the upper limit of n. This necessitates careful handling of ranges and offsets, which may not be as critical in simpler versions of the problem.

Overall, while the core concept remains the same, the differences in input size, indexing, and the need for efficiency in computation make this version distinct from the more straightforward versions of the digit counting problem.