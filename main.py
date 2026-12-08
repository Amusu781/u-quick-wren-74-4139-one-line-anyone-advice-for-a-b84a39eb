"""u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.

One line of advice for someone starting over.

The advice is one finishable act -- finish one small thing before
lunch -- paired with a reframe: a fresh start is not a plan, it is
the proof that you can still finish something. Warm, specific, and
true about beginning again, with no worn phrases about journeys or
chapters.
"""

import os
import shutil

TEXT = "Finish one small thing before lunch — a fresh start is not a plan, it is the proof that you can still finish something."


def main():
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of out_dir; never delete out_dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(TEXT) <= 120
    assert TEXT.strip()
    assert TEXT.count(".") == 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
