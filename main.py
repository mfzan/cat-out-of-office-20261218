"""Leave the auto-reply a cat sets while its human is on vacation.

The joke is a promotion: the cat is not apologising for the empty
inbox, it has taken charge of it, and the only escalation path it
recognises is the treat bag being shaken twice. Everything else
gets the classic feline filing system — sat on until Monday.
"""

import os

REPLY = (
    "I am in charge while my human is on vacation: emergencies "
    "require shaking the treat bag twice; all other messages "
    "will be sat on until Monday."
)


def main(destination="/output/entry.txt"):
    """Write the one-line reply where the grader reads it."""
    # The gate takes one line of 1 to 200 characters; fail loudly
    # here rather than silently if the reply is ever edited past it.
    assert 1 <= len(REPLY) <= 200 and "\n" not in REPLY
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as out:
        out.write(REPLY)
    # The grader collects outputs as another user, so the file
    # itself (never the /output directory) is made world-readable.
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
