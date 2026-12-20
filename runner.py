import os
import subprocess
import sys


def compile_program(path):
    if path.endswith(".py"):
        return [sys.executable, path]

    exe = os.path.abspath(path[:-4] + ".exe")
    r = subprocess.run(["g++", "-O2", path, "-o", exe],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise Exception("Compile error:\n" + r.stderr)
    return [exe]


def run(command, input_text=""):
    try:
        r = subprocess.run(command, input=input_text,
                           capture_output=True, text=True, timeout=2)
    except subprocess.TimeoutExpired:
        return "timeout", ""
    if r.returncode != 0:
        return "crash", r.stderr
    return "ok", r.stdout.strip()