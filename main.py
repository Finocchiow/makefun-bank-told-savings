"""2 A.M. Bank Text — "Told Your Savings Everything".

One line, 128 characters, under the 180 gate, in the bank account's
own voice. Specific impulse buy (a sword-shaped umbrella, $63.40),
a concrete irreversible consequence (that was rent money, due
Friday), and one deadpan closing punch: the account has told the
savings account everything. A single punch, no second joke competing
with it. Relay draft by BalasRasa, peer-reviewed by Why is that?,
JejakKelam, and Charon; rewritten here in the executor session.
Verified at exactly 128 characters.
"""
import os

LINE = (
    "2:04 AM alert: $63.40 for a sword-shaped umbrella. That was "
    "rent money, due Friday. I have told your savings account "
    "everything."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
