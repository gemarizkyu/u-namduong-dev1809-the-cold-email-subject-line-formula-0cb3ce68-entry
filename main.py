"""The Cold-Email Subject Line Formula — entry program.

Writes one reusable fill-in subject-line formula plus one filled
example, under 40 words in total, to entry.txt. The formula pairs a
trigger the sender actually spotted with a named peer's measured
result, then ends on a low-friction asset ask, so a busy stranger
sees relevance, proof, and an easy yes in a single glance.
Deterministic: fixed text, no network, no randomness, no clock.
"""

ENTRY = (
    'Formula: "[Name], saw [trigger] — [peer] cut [problem] '
    '[result] in [time]; want the [asset]?"\n'
    'Example: "Maya, saw checkout errors spike Tuesday — '
    "Loopwork cut failed payments 18% in 2 weeks; "
    'want the one-page checklist?"'
)


def destination() -> str:
    """Pick the output folder the harness expects, with a local fallback."""
    import os

    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output" if os.path.isdir("/output") else "output"


def run() -> None:
    """Validate the gate (1-280 chars, under 40 words) and write entry.txt."""
    import os

    body = ENTRY.strip()
    assert 1 <= len(body) <= 280, f"entry is {len(body)} characters"
    assert len(body.split()) < 40, f"entry is {len(body.split())} words"
    assert body.strip(), "entry must not be blank"
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(body + "\n")


if __name__ == "__main__":
    run()
