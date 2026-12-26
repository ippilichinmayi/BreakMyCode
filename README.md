# BreakMyCode

Finds a small input that makes your competitive programming solution fail.

Paste a problem statement, its sample and your C++ or Python solution. BreakMyCode asks Gemini for a slow but simple brute force and a random input generator, then compares your solution with the brute force until the outputs differ.

**Try the demo:** https://breakmycode.streamlit.app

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

## Public demo

`demo/streamlit_app.py` is a version that is safe to host. It only runs the solutions stored in `cases/`, uses the brute forces in `reference/`, and needs no API key. The full app must not be hosted publicly, because it runs any code pasted into it without a sandbox.

```bash
streamlit run demo/streamlit_app.py
```

## Evaluation

`cases/` has 15 problems with 44 wrong and 18 correct solutions in Python and C++. The bugs were planted on purpose. Topics: dynamic programming, binary search, graphs, strings, stacks, prefix sums, greedy and intervals.

```bash
python evaluate.py --reference   # hand-written helpers from reference/, no API key needed
python evaluate.py               # helpers written by Gemini
python evaluate.py lis lcs       # only the problems you name
```

Results on 23 December 2026, with 1,000 tests per strategy:

| Helpers | Strategy | Wrong solutions caught | Average tokens in failing input |
|---|---|---|---|
| Gemini | Small to large | 41 of 44 | about 4.5 |
| Gemini | Random at max size | 41 of 44 | about 9.3 |
| Reference | Small to large | 41 of 44 | 4.4 |
| Reference | Random at max size | 41 of 44 | 8.5 |

There were no false alarms on the 18 correct solutions with either set of helpers.

The Gemini row combines two runs. In the first, `next_greater` stopped because Gemini was unavailable (503) and `grid_path` stopped because a test program did not compile on an older compiler. Both were rerun after a fix. The averages are approximate because they are combined from rounded figures. Gemini can write different helpers each time, so results may vary.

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
