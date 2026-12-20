import os

from llm import make_helpers
from runner import compile_program
from stress import LEVELS, find_failure

# name: (levels, seeds per level). Both strategies get the same 1000 tests.
STRATEGIES = {
    "small-to-large": (LEVELS, 200),
    "random at max size": (LEVELS[-1:], 1000),
}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def files_in(folder):
    if not os.path.isdir(folder):
        return []
    return [os.path.join(folder, f) for f in sorted(os.listdir(folder))]


def evaluate(strategies=STRATEGIES):
    caught = {name: 0 for name in strategies}
    sizes = {name: [] for name in strategies}
    total_wrong = 0
    total_correct = 0
    false_alarms = 0

    for problem in sorted(os.listdir("cases")):
        folder = os.path.join("cases", problem)
        print("Problem:", problem)
        make_helpers(read(os.path.join(folder, "problem.txt")),
                     read(os.path.join(folder, "sample_in.txt")),
                     read(os.path.join(folder, "sample_out.txt")))
        gen = compile_program("gen_ai.py")
        brute = compile_program("brute_ai.py")

        for path in files_in(os.path.join(folder, "wrong")):
            total_wrong += 1
            wrong = compile_program(path)
            for name, (levels, seeds) in strategies.items():
                failure = find_failure(gen, brute, wrong, levels, seeds)
                if failure:
                    caught[name] += 1
                    sizes[name].append(len(failure[0].split()))
                print("  ", os.path.basename(path), name, "->", "caught" if failure else "missed")

        for path in files_in(os.path.join(folder, "correct")):
            total_correct += 1
            if find_failure(gen, brute, compile_program(path)):
                false_alarms += 1
                print("  FALSE ALARM on", path)

    print()
    print("Wrong solutions:", total_wrong, "| correct solutions:", total_correct,
          "| false alarms:", false_alarms)
    for name in strategies:
        avg = sum(sizes[name]) / len(sizes[name]) if sizes[name] else 0
        print(name + ": caught", caught[name], "of", total_wrong,
              "| average numbers in failing input:", round(avg, 1))


if __name__ == "__main__":
    evaluate()