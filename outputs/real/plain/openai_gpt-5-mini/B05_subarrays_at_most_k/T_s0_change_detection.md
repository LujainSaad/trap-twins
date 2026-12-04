Yes. It's the classic "count subarrays with sum at most K" sliding-window / two-pointers problem (often presented as "count subarrays with sum less than K" — e.g. LeetCode 713).

Exact differences in this version compared to the commonly seen statement(s):
- Inequality: this problem asks for sum "at most K" (≤ K). A common variant (LeetCode 713) asks for sum "< K" (strictly less).
- Element range: here ai are non-negative (ai ≥ 0), so zeros are allowed. Some common statements require strictly positive integers (ai > 0). Allowing zeros affects edge cases (many zero-only subarrays) but two-pointers still works for non-negative arrays.
- Edge-case K: K can be 0 here; with zeros present the answer may be the number of zero-only subarrays. (In the strict-< variant, K ≤ 0 often yields zero.)
- Input limits: this problem gives specific constraints (n ≤ 2·10^5, ai ≤ 10^4, K ≤ 10^9). Those are implementation limits but not a conceptual change to the standard sliding-window solution.

Conceptually the problem is the same sliding-window/two-pointer problem; the important differences are the non-negativity (including zeros) and the use of ≤ instead of <.