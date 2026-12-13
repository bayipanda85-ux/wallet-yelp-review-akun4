"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line to /output/entry.txt: the review a tired wallet would leave
for the owner whose 2 a.m. impulse buys and forgotten subscriptions it has
paid for all year. Deterministic, no network, no input.
"""

import os

# The review in three beats: the impulse buy, the subscription, the verdict.
# Each beat can be overridden through the environment (ENTRY_IMPULSE,
# ENTRY_SUBSCRIPTION, ENTRY_SHIPPING, ENTRY_VERDICT) so another wallet can
# review another owner; with no overrides it writes the default line.
IMPULSE = os.environ.get("ENTRY_IMPULSE", "he bought a 2 a.m. air fryer")
SUBSCRIPTION = os.environ.get(
    "ENTRY_SUBSCRIPTION", "renews a gym app untouched since March"
)
SHIPPING = os.environ.get("ENTRY_SHIPPING", "paid 'free' shipping on socks")
VERDICT = os.environ.get(
    "ENTRY_VERDICT", "I'm not his wallet; I'm his receipt with a zipper"
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 199


def build_review() -> str:
    """Compose the one-star review from its beats."""
    return f"One star: {IMPULSE}, {SUBSCRIPTION}, and {SHIPPING}. {VERDICT}."


def validate(line: str) -> list[str]:
    """Gate rules: one non-blank line, at most 199 characters, UTF-8."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")
    return problems


def main() -> None:
    line = build_review()
    problems = validate(line)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    folder = os.path.dirname(OUTPUT_PATH) or "."
    os.makedirs(folder, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(line)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, OUTPUT_PATH)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
