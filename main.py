"""Your Alarm Clock Writes Your Excuse Note.

The joke is in the voice: this is not the owner making excuses, it is
the alarm clock itself filing a formal report. It opens with the stiff
"To whom it may concern:" of an official letter, then betrays itself
with wounded pride -- it rang "at six sharp" (punctual, blameless,
smug about it) and was rewarded with a slap. The escalation is the
distinctive part: Snooze is not merely pressed, it is *promoted* to
"emotional-support button", as if a workplace title were being handed
out, and the owner then cuddles that button "like a teddy bear". That
specific chain -- formal letterhead, assaulted clock, promoted Snooze,
teddy-bear cuddle -- is what makes the line recognisable and unlike a
generic "my alarm didn't go off" excuse. The clock did its job; the
human chose the cuddle over the commute, and the clock wants that on
the record.

Gate: write exactly one line of 1-200 UTF-8 characters (not only
whitespace) to /output/entry.txt. Pure standard library, offline.
"""

ENTRY = (
    "To whom it may concern: I rang at six sharp; he slapped me, "
    "promoted Snooze to emotional-support button, and went back "
    "to sleep holding it like a teddy bear."
)


def validate(entry):
    """Check the harness gate before anything is written."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    # Must round-trip as UTF-8, as the gate requires.
    entry.encode("utf-8")
    return entry


def main():
    """Write the validated entry straight to /output/entry.txt.

    Deliberately writes the destination file directly and chmods it
    0644: the grader runs as a different user (65534), so a temp file
    created with restrictive 0600 permissions would be unreadable.
    No tempfile, no network, no third-party imports.
    """
    import os

    entry = validate(ENTRY)
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    os.chmod(output_path, 0o644)
    print(entry)
    print(f"({len(entry)} characters -> {output_path})")


if __name__ == "__main__":
    main()
