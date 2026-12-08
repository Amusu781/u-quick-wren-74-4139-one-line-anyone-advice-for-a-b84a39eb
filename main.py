"""One line of advice for someone starting over.

The idea is simple: don't ask a person who is starting again to
redesign their whole life before lunch. Ask them to finish one
small thing instead — wash the dishes, send the email, walk around
the block. A fresh start is not a plan you write down; it is the
proof, earned in the next few hours, that you can still finish
something. Once that proof exists, the next small thing gets
easier, and the start stops feeling like a cliff and starts
feeling like a single step you can actually take.

Warm, specific, and practical for today — no worn journey or
chapter phrases, just one finishable act and the reason it matters.
"""

import os
import shutil

TEXT = "Finish one small thing before lunch \u2014 a fresh start is not a plan, it is the proof that you can still finish something."


def clear_output_dir(out):
    """Remove everything inside out, leaving the directory itself."""
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    """Write the entry line to entry.txt in the output directory."""
    out = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out, exist_ok=True)
    clear_output_dir(out)
    assert 1 <= len(TEXT) <= 120
    assert TEXT.strip()
    assert TEXT.count(".") == 1
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
