from google import genai
from pydantic import BaseModel
import time

from runner import compile_program, run


class Helpers(BaseModel):
    brute: str
    generator: str


PROMPT = """You are helping test a competitive programming solution.
Read the problem below and write two Python 3.9 programs using only the standard library.

brute: reads one input from stdin and prints the correct answer. Use the simplest
exhaustive method. Speed does not matter because inputs are tiny.

generator: run as `python gen_ai.py SEED MAX_N MAX_VALUE`. Call random.seed(SEED) and
print ONE random input in exactly the problem's input format. Keep sizes at most MAX_N
and absolute values at most MAX_VALUE, while obeying the problem's constraints.

PROBLEM:
"""
MODELS = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"]

def write(name, text):
    with open(name, "w", encoding="utf-8") as f:
        f.write(text)


def make_helpers(problem, sample_in, sample_out):
    """Ask Gemini for a brute force and a generator, save them, and check the brute force."""
    client = genai.Client()
    response = None
    last_error = None
    for model in MODELS:
        for attempt in range(4):
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=PROMPT + problem,
                    config={"response_mime_type": "application/json",
                            "response_schema": Helpers},
                )
                break
            except Exception as e:
                last_error = e
                time.sleep(2 ** (attempt + 1))   # wait longer after each failure
        if response is not None:
            break

    if response is None:
        raise Exception("Gemini is busy or unavailable. Last error: " + str(last_error))

    write("brute_ai.py", response.parsed.brute)
    write("gen_ai.py", response.parsed.generator)

    # The model can be wrong, so test its brute force on the sample first.
    status, output = run(compile_program("brute_ai.py"), sample_in)
    if status != "ok" or output.split() != sample_out.split():
        raise Exception("The model's brute force failed the sample.\n"
                        "Status: " + status + "\nGot: " + output +
                        "\nExpected: " + sample_out + "\nTry again.")
    return response.parsed.brute, response.parsed.generator