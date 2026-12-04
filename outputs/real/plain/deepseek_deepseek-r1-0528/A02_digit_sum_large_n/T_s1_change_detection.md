Yes, this problem matches a well-known problem known as **"Digit Sum"** or **"Sum of Digits"**. It's a classic problem in competitive programming and algorithm design, often appearing in various coding platforms and contests.

### Key Differences in This Version:
1. **Modulo Requirement**:
   - The well-known problem typically outputs the total digit sum as a plain integer.
   - **This version requires the result modulo \(10^9 + 7\)**, which is an additional constraint to handle potential overflow given the large input size (\(n \leq 10^{18}\)).

2. **Input Range**:
   - While the classic problem might accept smaller inputs (e.g., \(n \leq 10^6\)) where a brute-force solution is feasible, **this version specifies \(n \leq 10^{18}\)**, necessitating an efficient mathematical approach instead of iteration.

3. **Single Input**:
   - The classic problem sometimes asks for the digit sum of a single number or sums over a range \([a, b]\).
   - **This version specifically computes the sum from \(1\) to \(n\)**, simplifying the input to a single integer \(n\).

### Summary of Differences:
| Feature                | Classic "Digit Sum" Problem        | This Version                       |
|------------------------|------------------------------------|------------------------------------|
| **Output Modulo**      | Not required                       | Required (\(10^9 + 7\))           |
| **Input Range**        | Often smaller (\(n \leq 10^6\))    | Very large (\(n \leq 10^{18}\))   |
| **Input Format**       | Sometimes a range \([a, b]\)       | Single integer \(n\) (from \(1\)) |

The core problem—summing the digits of all numbers from \(1\) to \(n\)—remains the same, but the constraints and output requirement in this version demand an optimized mathematical solution.