#!/usr/bin/env python3
"""One-star review of Planet Earth.

Writes one short review to /output/entry.txt. The complaint is a real,
verifiable fact, not a vague grumble: the Moon really is receding from
Earth at about 3.8 cm a year. The joke pairs that slow cosmic fact with
a very human commitment — a 30-year mortgage — and lands on the
consequence: the tenant is locked in while the planet's only satellite
is already moving out.
"""

TEXT = (
    "One star. The Moon is drifting away at 3.8 cm a year and nobody told me "
    "\u2014 I just signed a 30-year mortgage on a planet whose only satellite "
    "is moving out."
)


def main() -> None:
    # Self-gate: the sealed scorer requires UTF-8 text of 1-159
    # characters, not only whitespace, on a single line.
    body = TEXT.strip()
    assert 1 <= len(body) <= 159, f"review is {len(body)} chars"
    assert body.strip(), "review is blank"
    assert "\n" not in body, "review must be one line"
    # The review's numbers must be the ones the joke needs.
    assert "3.8 cm" in body and "30-year" in body, "review lost its numbers"
    # The written file (text plus its newline) must also fit the gate.
    assert len(TEXT) + 1 <= 159, "written file exceeds 159 chars"
    # OUTPUT_DIR is overridable for local testing; the grader uses
    # /output. Never remove, rename or re-permission the directory
    # itself — it may be a root-owned mount point.
    import os

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
