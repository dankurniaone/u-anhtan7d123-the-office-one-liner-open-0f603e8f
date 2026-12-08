"""Office one-liner entry 2: tournament winner, re-authored from scratch.

Tournament (specificity / surprise / freshness, max 15), scored vs the
judge brief (office life first, earned twist, fresh, tight, real voice):
- incumbent HR email line: 13/15 (5/4/4) -- two timestamped beats, but
  both are the same twist (authority figures violating the balance they
  preach); no escalation or reversal in the second beat.
- plants "thriving team": 14/15; "take ownership" printer: 14/15;
  fire-drill promotion: 14/15; ping-pong photo tournament: 15/15 but
  its leap (a photo of a table) is less earned than the winner's.
- WINNER: 15/15 (5/5/5). Two distinct earned twists: the absurd
  replacement (a screensaver of fish), then HR celebrating it with a
  photo titled "our thriving team". Three-beat concrete scene with
  months, no stock phrases, break-room voice.
Verified: 172 chars, 1 line, UTF-8, inside the 1-280 gate. Runner-up
ping-pong variant also 15/15 on the rubric but loses on earned-ness:
its leap (a photo of a table) is less motivated than the screensaver.
"""

import os

# (text, specificity, surprise, freshness) -- program picks the winner.
CANDIDATES = [
    ("HR sent a 400-word email about work-life balance at 11:47 p.m. "
     "My boss replied-all at 5:58 a.m.: 'Please read before 7.'",
     5, 4, 4),
    ("All 14 office plants died in January. Facilities replaced them "
     "with plastic ones in February. HR emailed a photo in March titled "
     "'our thriving team.'", 5, 5, 4),
    ("My boss told me to 'take ownership' of the printer. It has not "
     "worked since 2019. It is now the only thing I own at this company.",
     4, 5, 5),
    ("The fire drill was at 2 p.m. My manager stayed at his desk 'to "
     "finish an email.' The fire warden wrote his name down. He got a "
     "promotion in April.", 5, 5, 4),
    ("The office fish died in January. Facilities replaced them with a "
     "screensaver of fish in February. HR emailed a photo of the "
     "screensaver in March titled 'our thriving team.'", 5, 5, 5),
    ("Our ping-pong table broke in January. Facilities replaced it with "
     "a photo of a ping-pong table. HR booked a tournament on it for "
     "March.", 5, 5, 5),
]

WINNER = max(CANDIDATES, key=lambda c: (c[1] + c[2] + c[3], c[1], c[2]))


def main():
    line = WINNER[0]
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, gate is 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
