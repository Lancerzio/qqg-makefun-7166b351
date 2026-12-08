from pathlib import Path

PROMPT = """Act as the TypeScript engineer shipping [APP] for [USER]. Use [RUNTIME/TOOLS] within [CONSTRAINTS]. Deliver [ACCEPTANCE CRITERIA].

Turn each criterion into an observable test before coding. State assumptions and choose the smallest reversible defaults. Keep existing contracts. Enable strict, noUncheckedIndexedAccess and exactOptionalPropertyTypes. No any, unchecked assertions, suppression or non-null assertions. Parse unknown input at boundaries, model expected failures with typed results and handle unexpected errors at the entrypoint.

Test the main path, bad input and dependency failure; map tests to acceptance criteria. From a clean checkout, install from the lockfile and run typecheck, lint, tests, production build and one built-app smoke test. Fix failures and rerun every gate. Return a proof table: criterion | test | result. Give gate commands, exit codes and test counts; flag failed or unrun gates as blockers."""


def main():
    Path("/output/entry.txt").write_text(PROMPT, encoding="utf-8")


if __name__ == "__main__":
    main()
