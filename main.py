"""One-sentence entry: the umbrella's excuse for folding in the storm."""

import os

MAX_CHARS = 200


def load_line(repo_dir):
    with open(os.path.join(repo_dir, "entry.txt"), encoding="utf-8") as f:
        return f.read().strip()


def main():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    line = load_line(repo_dir)
    if not line or "\n" in line or len(line) > MAX_CHARS:
        raise ValueError(f"entry must be one line of at most {MAX_CHARS} chars")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
