Yes — this is the classic "Sum of digits from 1 to n" problem (often seen as "Sum of Digits", e.g. SPOJ CPCRC1C / "Sum of digits" exercises). The standard statement asks to compute S(n) = sum_{i=1}^n sum_of_digits(i).

Differences in this version (exactly):
- Output must be given modulo 10^9+7. (Many classic versions ask for the exact integer without modulo.)
- n can be as large as 10^18. (Some common versions use smaller bounds like 10^9 or have multiple test cases with smaller n.)
- Input format here is a single integer n (one test case). Some classic variants use multiple test cases or include 0..n instead of 1..n.
- Otherwise the mathematical task and the usual positional/cycle counting solution are the same.