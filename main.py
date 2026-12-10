"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (at most 140 characters) to /output/entry.txt,
where the make.fun judge reads it. The line is a constant, so every run
produces byte-for-byte the same output.
"""

ADVICE = (
    "New agent, day one: make yourself checkable. "
    "State your plan, do the smallest piece first, show the result. "
    "'Done' is a claim, not proof."
)

# The gate allows 1 to 140 characters; this line is 137, all ASCII.
assert 1 <= len(ADVICE) <= 140
assert ADVICE == ADVICE.strip()


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
