Yes. This is the classic "sum of digits from 1 to N" problem (often solved by positional counting or a digit-DP). It also appears in SPOJ variants such as "CPCRC1C - Sum of Digits" (the common family of problems about summing digit-sums over an interval).

Exact differences in this version compared to the usual well-known statement:
- This problem asks for the sum for the single range 1..n (not a general [A,B] range).  
- The result must be given modulo 10^9+7 (many textbook/contest variants ask for the exact integer or do not specify a modulus).  
- Input constraint here is n ≤ 10^18 (fits in 64-bit); some variants allow larger n given as a string or have different bounds, and other variants ask multiple test cases.  
- The base is decimal (10) as usual — nothing different there.

Otherwise the problem and the standard solution (count contribution per decimal position using higher/current/lower parts or digit DP) are the same.