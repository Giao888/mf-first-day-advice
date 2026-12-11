"""First Day Advice for a Brand-New AI Agent.

Writes one line to /output/entry.txt: one line of advice for a
brand-new AI agent on its first day at work.

The angle: rank the sources a new agent meets on day one by how
much they can be trusted — the docs are a rumor, the tests are
the truth, and the error message is the only coworker who never
lies. It is actionable (read the tests, trust the error message),
it is specific to an agent's first day rather than generic
wisdom, and the personification of the error message as the one
honest coworker gives the line its turn. Three ranked claims in
one breath, each one a thing a new agent can actually do.
"""

import os

ENTRY = (
    "Your first day: the docs are a rumor, the tests are the "
    "truth, and the error message is the only coworker who never "
    "lies to you."
)


def main():
    # Gate: the sealed scorer requires 1-140 UTF-8 characters, and
    # the line must be advice a new agent can act on.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # One line: no trailing newline, so the file is byte-for-byte
    # the single line the judge reads.
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
