# How to add a new item

1. Copy this folder and rename the copy, for example `A01_fibonacci_large_n`.
   Folders whose name starts with `_` are ignored by the scripts.
2. Fill in these files (examples: look at `B01_xor_subarray`):

| File | What it holds |
| --- | --- |
| `meta.json` | name, type letter (A–F), type name |
| `statement_O.md` | the well-known original problem |
| `statement_S.md` | the same problem with a new story and words; same solution, same input/output format |
| `statement_T.md` | the trap twin: change ONE constraint or detail so the old solution is wrong |
| `ref_O.py` | correct solution for O (and S) |
| `ref_T.py` | correct solution for T |
| `trap_T_<name>.py` | the "old" solution a solver would wrongly reuse on T (you can add more than one) |
| `gen.py` | `gen_O(rng)` and `gen_T(rng)` return random input text; `KILLERS_T` = hand-made inputs where the trap fails |

3. Run `python make_tests.py <folder name>` and check that it reports at least 5 killer tests.
4. Check by hand that `ref_T.py` is really correct (compare with a slow brute-force solution on small inputs).
