import os

# The commit message lies with a straight face.
# "Tiny cleanup" is doing all the comic work.
# The diff stats confess what the subject denies.
# 214 files is the brief's number, kept exact.
# Added and removed lines make it feel like a real log.
# "Please do not look directly at it" is the sign-off.
# Deadpan understatement, no exclamation marks.
# One line of commit voice, nothing else.
# Revised: stats checked against a plausible diff.
LINE = (
    "chore: tiny cleanup (214 files, +8,412/-7,930); "
    "nothing else changed, please do not look directly at it"
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
