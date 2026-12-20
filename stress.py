import sys

from runner import compile_program, run

LEVELS = [(1, 2), (2, 3), (3, 5), (5, 10), (8, 20)]   # (max size, max value)
SEEDS_PER_LEVEL = 200


def find_failure(gen, brute, wrong, levels=LEVELS, seeds=SEEDS_PER_LEVEL):
    for max_n, max_value in levels:
        for seed in range(seeds):
            status, test = run(gen + [str(seed), str(max_n), str(max_value)])
            if status != "ok":
                raise Exception("Generator failed: " + status + " " + test)

            status, correct = run(brute, test)
            if status != "ok":
                raise Exception("Brute force failed: " + status + " " + correct)

            status, got = run(wrong, test)
            if status != "ok" or correct.split() != got.split():
                return test, correct, got, status
    return None


if __name__ == "__main__":
    wrong_file = sys.argv[1] if len(sys.argv) > 1 else "wrong.py"

    failure = find_failure(compile_program("gen_ai.py"),
                           compile_program("brute_ai.py"),
                           compile_program(wrong_file))

    if failure is None:
        print("No mismatch found")
    else:
        test, correct, got, status = failure
        print("Failed with status", status)
        print(test)
        print("Expected:", correct)
        print("Got:", got)