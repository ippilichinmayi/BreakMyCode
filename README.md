# BreakMyCode

Finds a small input that makes your competitive programming solution fail.

Paste a problem statement, its sample and your C++ or Python solution. BreakMyCode asks Gemini for a slow but simple brute force and a random input generator, then compares your solution with the brute force until the outputs differ.

## How it works

1. Gemini writes `brute_ai.py` and `gen_ai.py` for the problem.
2. The brute force must pass the sample before it is used.
3. Up to 1,000 random tests run in 5 stages, from 2 numbers or fewer up to 8, so the first failure is usually small enough to trace by hand.
4. A wrong answer, a crash or a run over 2 seconds counts as a failure.

## Setup

You need Python 3.9+ and `g++` on your PATH.

```bash
pip install -r requirements.txt
```

Set `GEMINI_API_KEY` in your environment, then start the app:

```bash
streamlit run app.py
```

## Evaluation

`cases/` has 15 problems with 44 wrong and 18 correct solutions in Python and C++. The bugs were planted on purpose. Topics: dynamic programming, binary search, graphs, strings, stacks, prefix sums, greedy and intervals.

```bash
python evaluate.py --reference   # hand-written helpers from reference/, no API key needed
python evaluate.py               # helpers written by Gemini
python evaluate.py lis lcs       # only the problems you name
```

Results with the reference helpers, 23 December 2026:

| Strategy (1,000 tests each) | Wrong solutions caught | Average tokens in failing input |
|---|---|---|
| Small to large | 41 of 44 | 4.4 |
| Random at max size | 41 of 44 | 8.5 |

There were no false alarms on the 18 correct solutions. These numbers measure the testing engine only. They do not show how often Gemini writes correct helpers, which `python evaluate.py` measures.

### What it misses

All 3 misses need inputs far bigger than the ones it generates:

- `next_greater/wrong/w3_slow.py` is O(n^2) and only times out when n is large.
- `union_length/wrong/w3_overflow.cpp` and `subarray_sum_k/wrong/w3_overflow.cpp` overflow a 32-bit integer.

## Limits

- Problems must have exactly one correct output.
- If Gemini's brute force is wrong but still passes the sample, the result can be wrong too.
- "No failing input found" does not prove that a solution is correct.
- Programs run on your machine without a sandbox, so only run code you trust.

## Tests

```bash
python -m unittest discover tests
```
