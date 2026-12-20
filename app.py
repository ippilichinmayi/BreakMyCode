import streamlit as st

from llm import make_helpers, write
from runner import compile_program
from stress import find_failure

st.title("BreakMyCode")
st.caption("Finds a small input that makes your solution fail. Run only code you trust.")

problem = st.text_area("Problem statement (include input format and constraints)", height=200)
left, right = st.columns(2)
sample_in = left.text_area("Sample input")
sample_out = right.text_area("Sample output")
language = st.radio("Language", ["cpp", "python"], horizontal=True)
code = st.text_area("Your solution", height=300)

if st.button("Break it"):
    if not (problem.strip() and sample_in.strip() and sample_out.strip() and code.strip()):
        st.warning("Fill in every box.")
        st.stop()

    user_file = "user_code.cpp" if language == "cpp" else "user_code.py"
    try:
        with st.spinner("Asking Gemini, then testing..."):
            brute_code, gen_code = make_helpers(problem, sample_in, sample_out)
            write(user_file, code)
            failure = find_failure(compile_program("gen_ai.py"),
                                   compile_program("brute_ai.py"),
                                   compile_program(user_file))
    except Exception as e:
        st.error("Something went wrong")
        st.code(str(e))
    else:
        if failure is None:
            st.success("No failing input found. This does not prove your code is correct.")
        else:
            test, correct, got, status = failure
            st.error("Your solution failed (status: " + status + ")")
            st.subheader("Input")
            st.code(test)
            st.subheader("Expected")
            st.code(correct)
            st.subheader("Your output")
            st.code(got or "(nothing)")
        with st.expander("Generated brute force and generator"):
            st.code(brute_code, language="python")
            st.code(gen_code, language="python")