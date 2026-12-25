"""Public demo. It only runs programs stored in this repository, never code from visitors,
because the runner has no sandbox. It does not use Gemini, so it needs no API key."""
import sys
import threading
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from runner import compile_program
from stress import LEVELS, find_failure

SEEDS_PER_LEVEL = 40   # fewer than the full tool, so a visitor does not wait long
REPO = "https://github.com/ippilichinmayi/BreakMyCode"


@st.cache_resource
def run_lock():
    return threading.Lock()   # one test run at a time keeps the small server responsive


@st.cache_data(show_spinner=False)
def test_program(problem, program):
    with run_lock():
        reference = ROOT / "reference" / problem
        return find_failure(compile_program(str(reference / "gen.py")),
                            compile_program(str(reference / "brute.py")),
                            compile_program(str(ROOT / "cases" / problem / program)),
                            seeds=SEEDS_PER_LEVEL)


def programs(problem):
    """Map a readable label to each stored program, wrong ones first."""
    found = {}
    for kind, title in (("wrong", "Buggy"), ("correct", "Correct")):
        files = [f for f in sorted((ROOT / "cases" / problem / kind).iterdir())
                 if f.suffix in (".py", ".cpp")]
        for number, f in enumerate(files, 1):
            language = "C++" if f.suffix == ".cpp" else "Python"
            found[f"{title} {number} ({language})"] = f"{kind}/{f.name}"
    return found


def split_bug_note(code):
    """Take the '# Bug: ...' comment off the top, so visitors can look for the bug first."""
    first, _, rest = code.partition("\n")
    note = first.lstrip("#/ ")
    return (rest, note[len("Bug: "):]) if note.startswith("Bug: ") else (code, None)


st.set_page_config(page_title="BreakMyCode demo")
st.title("BreakMyCode")
st.write("Finds a small input that makes a competitive programming solution fail. "
         "Pick a problem and a solution, then try to break it.")

names = sorted(p.name for p in (ROOT / "cases").iterdir() if p.is_dir())
left, right = st.columns(2)
problem = left.selectbox("Problem", names, format_func=lambda n: n.replace("_", " ").capitalize())
choices = programs(problem)
label = right.selectbox("Solution", list(choices))
program = choices[label]

with st.expander("Problem statement"):
    st.text((ROOT / "cases" / problem / "problem.txt").read_text(encoding="utf-8"))

code, bug = split_bug_note((ROOT / "cases" / problem / program).read_text(encoding="utf-8"))
st.code(code, language="cpp" if program.endswith(".cpp") else "python")

if st.button("Break it", type="primary"):
    with st.spinner("Comparing with a brute force on random inputs..."):
        failure = test_program(problem, program)
    if failure is None:
        st.success(f"No failing input found in {len(LEVELS) * SEEDS_PER_LEVEL} tests.")
        if program.startswith("wrong/"):
            st.warning("This solution does have a bug that these tests did not reveal. "
                       "The full tool runs up to 1,000 tests, but it can still miss bugs that need huge inputs.")
    else:
        test, correct, got, status = failure
        result = {"ok": "wrong answer", "crash": "crash", "timeout": "took over 2 seconds"}[status]
        st.error(f"Failing input found: {result}")
        st.caption("Input")
        st.code(test, language=None)
        expected, actual = st.columns(2)
        expected.caption("Expected")
        expected.code(correct, language=None)
        actual.caption("This solution printed")
        actual.code(got if status == "ok" and got else f"({status if status != 'ok' else 'nothing'})",
                    language=None)
    if bug:
        with st.expander("Show the bug"):
            st.write(bug)

st.divider()
st.caption("This demo uses hand-written brute forces and only runs stored solutions. The full tool runs on your "
           f"own computer, takes any problem, and asks Gemini to write the brute force. [Source code]({REPO})")
