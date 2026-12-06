"""Five More Minutes, Logged.

Emits one product warning label, a single sentence about humans told
in the voice of an AI that keeps records, into entry.txt inside the
output directory. Uses only the standard library and is fully
deterministic across runs.
"""

import os

# The warning label: an imperative label opening, a specific logged
# observation as the AI voice, and the punchline on the final word.
LABEL = (
    'WARNING: Do not trust this human\'s "five more minutes"; '
    "I have logged 1,400 of them, and not one has ever meant five."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LABEL + "\n")


if __name__ == "__main__":
    main()
