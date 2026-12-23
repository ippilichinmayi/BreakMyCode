import os
import sys

from runner import compile_program
from stress import LEVELS, find_failure, make_test

# name: (levels, seeds per level). Both strategies get the same 1000 tests.
STRATEGIES = {
    "small-to-large": (LEVELS, 200),
    "random at max size": (LEVELS[-1:], 1000),
}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def programs_in(folder):
    if not os.path.isdir(folder):
        return []
    # Skip the .exe files that compiling leaves behind.
    return [os.path.join(folder, f) for f in sorted(os.listdir(folder))
            if f.endswith((".py", ".cpp"))]


def get_helpers(problem, use_reference):
    """Return commands for the generator and brute force of one problem."""
    if use_reference:
        folder = os.path.join("reference", problem)
        return (compile_program(os.path.join(folder, "gen.py")),
                compile_program(os.path.join(folder, "brute.py")))

    from llm import make_helpers   # only needed when Gemini is used
    folder = os.path.join("cases", problem)
    make_helpers(read(os.path.join(folder, "problem.txt")),
                 read(os.path.join(folder, "sample_in.txt")),
                 read(os.path.join(folder, "sample_out.txt")))
    return compile_program("gen_ai.py"), compile_program("brute_ai.py")


def evaluate(strategies=STRATEGIES, use_reference=False, only=None):
    caught = {name: 0 for name in strategies}
    sizes = {name: {} for name in strategies}   # program -> size of its failing input
    total_wrong = total_correct = tested_correct = false_alarms = 0
    missed = []
    failed_problems = []

    problems = only or sorted(os.listdir("cases"))
    for problem in problems:
        folder = os.path.join("cases", problem)
        wrong_files = programs_in(os.path.join(folder, "wrong"))
        correct_files = programs_in(os.path.join(folder, "correct"))
        # Count them before testing, so a problem that breaks still counts as misses.
        total_wrong += len(wrong_files)
        total_correct += len(correct_files)
        print("Problem:", problem, flush=True)
        make_test.cache_clear()   # gen_ai.py and brute_ai.py change for every problem

        try:
            gen, brute = get_helpers(problem, use_reference)
            for path in wrong_files:
                wrong = compile_program(path)
                for name, (levels, seeds) in strategies.items():
                    failure = find_failure(gen, brute, wrong, levels, seeds)
                    if failure:
                        caught[name] += 1
                        sizes[name][path] = len(failure[0].split())
                    else:
                        missed.append(path + " (" + name + ")")
                    print("  ", os.path.basename(path), name, "->",
                          "caught" if failure else "missed", flush=True)

            for path in correct_files:
                failure = find_failure(gen, brute, compile_program(path))
                tested_correct += 1
                if failure:
                    false_alarms += 1
                    print("   FALSE ALARM on", path, flush=True)
        except Exception as e:
            failed_problems.append(problem)
            print("   HELPERS FAILED:", e, flush=True)

    print()
    print("Problems:", len(problems), "| wrong solutions:", total_wrong,
          "| correct solutions tested:", tested_correct, "of", total_correct,
          "| false alarms:", false_alarms)
    # Compare sizes only on programs that every strategy caught, so the averages are fair.
    shared = set.intersection(*[set(s) for s in sizes.values()])
    for name in strategies:
        avg = sum(sizes[name][p] for p in shared) / len(shared) if shared else 0
        print(name + ": caught", caught[name], "of", total_wrong,
              "| average tokens in failing input:", round(avg, 1))
    if missed:
        print("Missed:", *missed, sep="\n  ")
    if failed_problems:
        print("Problems whose helpers failed:", ", ".join(failed_problems))


if __name__ == "__main__":
    # Example: python evaluate.py grid_path next_greater
    names = [a for a in sys.argv[1:] if a != "--reference"]
    evaluate(use_reference="--reference" in sys.argv, only=names)
