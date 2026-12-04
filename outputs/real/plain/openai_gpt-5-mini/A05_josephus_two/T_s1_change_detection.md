Yes — this is the Flavius Josephus problem (the Josephus problem), specifically the k = 2 case.

Exact differences / notes for this version:
- It fixes k = 2 (every second person is removed). The general Josephus problem allows arbitrary k.
- Counting starts at person 1 and person 1 is not removed first (so the first removed is person 2). Some statements of Josephus vary the starting index or whether the first counted person is removed.
- Input size is up to 10^18, so you must handle very large n (the answer uses the closed form for the k = 2 case: if n = 2^m + l with 0 ≤ l < 2^m then survivor = 2l+1).

Otherwise this is exactly the standard Josephus(k=2) problem.