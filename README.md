# Trap-Twins

A benchmark for measuring the **Einstellung effect** in code-generating models: does a solver apply a familiar, memorized solution to a problem that has been minimally changed so that the familiar solution is wrong or too slow?

Each of the 30 items has three versions:

| Version | Meaning |
| --- | --- |
| **O** (original) | a well-known problem with a standard solution |
| **S** (surface twin) | the same problem, reworded with a new story; the original solution still works (control) |
| **T** (trap twin) | a minimal change of one constraint or sentence; the original solution is now wrong or too slow |

Items are grouped into five modification types, six items each: **A** constraint scaling, **B** operator swap, **C** domain change, **D** constraint inversion, **E** structure change.

## Contents

```
items/<ID>/
  statement_{O,S,T}.md   problem statements
  ref_O.py, ref_T.py     reference solutions
  trap_T_*.py            the old method applied to T ("trap solution")
  brute_T.py             slow brute-force solution used to verify ref_T.py
  gen.py                 random input generators and hand-made killer inputs
  meta.json              type, short name, and the one-sentence hint used in the hint condition
  tests/O, tests/T       test inputs and expected outputs; T tests also store the trap's output
check_items.py           ref_T.py vs brute_T.py on 150 random small inputs per item
make_tests.py            (re)builds all tests and results/benchmark_stats.csv
run_eval.py              --fetch: query models through OpenRouter; --judge: run and label answers
analyze.py               bootstrap CIs, McNemar tests, GEE model, cross-application check
config.json              models, samples, conditions, limits
```

## Labels

For a T answer: **Correct** (passes all tests), **Trapped** (fails at least one test, and on every failed test fails the same way as a trap solution: identical output, or both exceed the 4 s time / 2 GB memory limit), or **Other**.

The **Einstellung Index (EI)** of a model is the mean, over items whose O version the model solves in at least half of its samples, of the share of Trapped answers on T.

## Reproduce

```bash
python3 check_items.py            # verify all reference solutions
python3 make_tests.py             # rebuild tests (about 15 minutes)
python3 run_eval.py --mock        # full pipeline with two synthetic solvers (EI = 0% and 100%)
python3 run_eval.py --check-models
python3 run_eval.py --fetch       # needs an OpenRouter key in openrouter_key.txt
python3 run_eval.py --judge
python3 analyze.py                # needs pandas and statsmodels
```

Model answers are cached in `outputs/`, so a stopped run resumes without new API calls. Only the standard library is needed except for `analyze.py`.

## Results in the paper

`outputs/real/` holds every model answer (2,520 answers plus 360 change-detection answers, each with a
`.meta.json` file: served model, provider, tokens, cost, date). `results/` holds the judged labels
(`results.csv`), the statistics (`analysis/`), the mutation study (`mutation_results.csv`) and the
keyword coding of change detection (`change_detection_auto.csv`, made by `change_detect.py`).
Models were queried through OpenRouter on 26-27 November 2026.

## License

Code: MIT. Problem statements and tests: CC BY 4.0.
