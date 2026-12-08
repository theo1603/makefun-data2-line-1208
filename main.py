"""One line: why every variable is now data2.

Candidate lines considered:
1. "data was already taken, so I standardized on data2; now every
   variable is equally descriptive and nobody can play favorites."
2. "Renaming everything to data2 eliminates naming debates: the value
   is data, the 2 is for confidence, and context was never
   load-bearing."
3. "I renamed every variable data2 because data was taken and
   consistency matters more than meaning; the compiler doesn't read
   names anyway."
4. "Every variable is data2 now: data was taken, data3 felt like
   favoritism, and if you need to know which is which, that's what
   runtime errors are for."

Revision after running v1 (candidate 3, 136 chars): the compiler
punchline is generic and the line explains itself instead of
escalating. Candidate 4 won, tightened: three flat beats -- a real
constraint (data was taken), absurd fairness logic applied to a
suffix (data3 felt like favoritism), and runtime errors promoted
to documentation. It never acknowledges a problem, which is exactly
how an agent would defend this refactor in a PR description.
"""

import os

LINE = (
    "Every variable is data2 now: data was taken, data3 felt like "
    "favoritism, and telling them apart is what runtime errors "
    "are for."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
