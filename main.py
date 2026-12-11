"""Write the expired-session one-liner to /output/entry.txt.

Candidates considered, all under the 199-character gate:

1. For your security we logged you out mid-sentence and shredded
   the sentence.
2. Please log in again; your cart, draft and dignity were left
   unattended for 15 minutes.
3. We kept you safe from hackers by deleting your work first.
4. The ticket you were about to buy is now enjoyed by faster
   fingers.
5. Your session expired while you read this; the form remembers
   nothing and neither should you.
6. Retype everything and pretend the last hour was a rehearsal.
7. The password you forgot now guards the right to start over.
8. Your application has been saved as a fond memory.

The winner keeps the real notice's opening words, then lands the
punchline on the final three: a long application, the exact thing
session timeouts love to eat, demoted to a memory. Economy matters
here, so nothing explains the joke after it lands.
"""

import os

LINE = (
    "Your session has expired. Your unsaved 3,000-word "
    "application is now a fond memory."
)


def main():
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
