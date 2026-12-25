"""Set Me to Seven -- entry 3 (final), a toaster explains the charcoal.

Why this excuse is built the way it is:

Start with the hand on the dial. A toaster does not choose 7;
somebody chooses it, early, half awake, optimistic about bread.
Naming that setting first turns the whole line into a receipt:
the owner ordered maximum brown and is now disputing the delivery.

Then bring in the alarm, twice. Once could be an accident of
sleep. Twice is a policy. The kitchen announced the fire in the
only language available to it, the owner filed both announcements
under later, and the toast kept its appointment with the coils.
That repetition is the petty detail a guilty appliance would cite
in its own defence, itemised, with dates it cannot actually know.

Close with the snooze button, because it is the real co-author.
Every extra nine minutes in bed was borrowed against breakfast,
and the interest was paid in smoke. Saying the toaster merely
finished a job somebody else started flips the accusation without
raising its voice: deadpan, put-upon, faintly pleased with itself.

Tone checks: first person throughout, no apology, no shrug, no
generic accident. One sentence, one line, comfortably inside the
160-character gate, no title and no quotation marks in the entry.
The image should be instant -- black toast, ringing alarm, owner
in pyjamas performing surprise at consequences they scheduled.

The program below does one small honest thing: it writes that
line, exactly, to entry.txt inside MAKEFUN_OUTPUT_DIR when the
grader provides one, otherwise to /output/entry.txt, creating
the directory if needed and adding a single trailing newline.
"""

import os

LINE = (
    "You set me to 7, ignored the smoke alarm twice, and now act "
    "surprised I finished the job your snooze button started."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(
        os.path.join(output_dir, "entry.txt"),
        "w",
        encoding="utf-8",
        newline="\n",
    ) as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
