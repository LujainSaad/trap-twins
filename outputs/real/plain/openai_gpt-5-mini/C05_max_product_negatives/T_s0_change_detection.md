Yes — this is the classic "Maximum Pairwise Product" (aka "Max Pairwise Product", sometimes shown in algorithmic toolbox / competitive programming tutorials).

Exactly what is different in this version compared to the usual/well-known one:
- Title: here it's called "Best Pair" (cosmetic).
- Value range: this version explicitly allows negative values (ai ∈ [−10^9, 10^9]). Some simpler textbook versions restrict ai ≥ 0.
- Output: asks for the product itself (which can be up to about 10^18 in magnitude), so a 64-bit integer is needed in C/C++ (Python int is fine). Some variants ask for the indices of the two numbers instead.
- Constraints: n up to 2·10^5 and ai up to 10^9 (specific limits); some versions use different limits.
- No modulo: the product must be printed as an exact integer (no modulo arithmetic).

(The algorithm/idea — consider the two largest and the two smallest values and take the maximum of their products — is the same as the well-known problem.)