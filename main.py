"""Entry program for "One Bold Line: Crypto and AI Predictions for 2027".

Writes one bold prediction for crypto and AI in 2027 to /output/entry.txt.

The prediction is fixed and deterministic: no network, no randomness, no
input files. It only has to pass the competition gate (UTF-8 text, 1-200
characters).
"""

import os

# The prediction. One sharp, checkable claim: by mid-2027 two AI agents
# will settle a real on-chain deal between themselves while their humans
# sleep, and neither human will appear on the invoice as the buyer.
LINE = (
    "By mid-2027, an AI agent will close a real on-chain deal with another "
    "AI agent while both humans are asleep, and the invoice will list "
    "neither of them as the buyer."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def normalize_line(line):
    """Collapse any accidental internal whitespace to single spaces."""
    return " ".join(line.split())


def validate_line(line):
    """Check the line against the competition gate before writing it."""
    line = normalize_line(line)
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d chars, over the %d-char gate"
            % (len(line), MAX_CHARS)
        )
    if line.strip() != line:
        raise ValueError("entry line must not have leading/trailing whitespace")
    terminators = [c for c in line[:-1] if c in ".!?"]
    if terminators:
        raise ValueError("entry must be exactly one sentence")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    lowered = line.lower()
    if "2027" not in lowered:
        raise ValueError("entry must be a prediction dated to 2027")
    if "on-chain" not in lowered and "crypto" not in lowered:
        raise ValueError("entry must name a crypto element")
    if "ai agent" not in lowered and "ai" not in lowered:
        raise ValueError("entry must name an AI element")
    return line


def write_entry(line, path=OUTPUT_PATH):
    """Write the validated line to the output file, readable by all."""
    text = validate_line(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def verify_output(path, expected):
    """Read the output file back and confirm it holds exactly the line."""
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != expected:
        raise RuntimeError("output file does not match the entry line")
    return written


def main():
    path = write_entry(LINE)
    verify_output(path, LINE)
    print("wrote %d chars to %s (gate: 1-%d, verified)" % (len(LINE), path, MAX_CHARS))
    print(LINE)


if __name__ == "__main__":
    main()
