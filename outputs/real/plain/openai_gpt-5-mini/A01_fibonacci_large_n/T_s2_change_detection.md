Yes. It's the standard "compute the nth Fibonacci number modulo M" problem (commonly solved with fast doubling or matrix exponentiation). Sometimes called "Fibonacci Number" or "Nth Fibonacci modulo M" on many judges.

Exact differences in this version compared to the canonical/well-known statement:
- Initial indexing: this version defines F(1)=F(2)=1 (many canonical statements use F(0)=0, F(1)=1). (These are equivalent up to an index shift.)
- Modulus fixed: M = 10^9+7 is fixed here; canonical variants may allow an arbitrary modulus m or no modulus at all.
- n range: here n ∈ [1, 10^18]. Other variants may use different bounds (smaller bounds where simple DP suffices, or much larger bounds requiring different techniques).
- Input/output format: single integer input and output F(n) mod 10^9+7. Some versions have multiple test cases or ask for different outputs (e.g., exact F(n) or F(n) mod m for varying m).
- Because the modulus is prime and fixed, implementations typically use standard fast-doubling with modular arithmetic; canonical problems with arbitrary m sometimes need Pisano-period considerations or different optimizations.