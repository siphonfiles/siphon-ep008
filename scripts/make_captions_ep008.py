"""English captions (SRT) for ep. 008, from the exact voice timeline + the spoken lines turned back into
written form (digits, names). Timing: graphics/motion/ep008_full.timeline.json (voice events).
Usage: python3 scripts/make_captions_ep008.py  ->  episodes/publish/008-captions-en.srt
"""
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = [("the twenty-ninth of October", "29 October"), ("The twenty-ninth of October", "29 October"),
     ("more than six billion dollars", "more than $6 billion"), ("about twenty minutes", "about 20 minutes"),
     ("In seventeen years", "In 17 years"), ("December the fifth, twenty twenty-six", "5 December 2026"),
     ("after eight in the evening, universal time", "after 8pm, Universal Time"),
     ("six point three billion dollars", "$6.3 billion"), ("around ten blockchains", "around 10 blockchains"),
     ("Trader Traitor", "TraderTraitor"), ("two point eight five billion dollars", "$2.85 billion"),
     ("ninety-eight percent", "98%"), ("back fifteen years", "back 15 years"),
     ("In twenty fourteen, Mount Gox", "In 2014, Mt. Gox"), ("six hundred and fifty thousand bitcoin", "650,000 bitcoin"),
     ("eight hundred and fifty thousand", "850,000"), ("About two hundred thousand", "About 200,000"),
     ("September twenty eleven", "September 2011"), ("twenty thirteen", "2013"),
     ("August twenty sixteen", "August 2016"),
     ("A hundred and nineteen thousand, seven hundred and fifty-four bitcoin", "119,754 bitcoin"),
     ("more than two thousand", "more than 2,000"),
     ("ninety-four thousand, six hundred and forty-three", "94,643"),
     ("February twenty twenty-five", "February 2025"), ("one and a half billion dollars", "$1.5 billion"),
     ("the fourth of February", "4 February"), ("Seventeen days later", "17 days later"),
     ("three point four billion dollars", "$3.4 billion"), ("in twenty twenty-five", "in 2025"),
     ("two point zero two billion", "$2.02 billion"), ("the thirtieth of July", "30 July"),
     ("eighteen hundred bitcoin", "1,800 bitcoin"), ("five thousand two hundred addresses", "5,200 addresses"),
     ("twelve hundred addresses in forty-one minutes", "1,200 addresses in 41 minutes"),
     ("March twenty twenty-one", "March 2021"), ("about forty bits", "about 40 bits"),
     ("the fifteenth of August, twenty ten", "15 August 2010"),
     ("block seventy-four thousand, six hundred and thirty-eight", "block 74,638"),
     ("a hundred and eighty-four billion bitcoin", "184 billion bitcoin"),
     ("about five hours", "about 5 hours"), ("The hundred and eighty-four billion", "The 184 billion"),
     ("September twenty eighteen", "September 2018"), ("on the seventeenth", "on the 17th"),
     ("January twenty fifteen", "January 2015"),
     ("Two hundred and fifty-six addresses", "256 addresses"), ("one-bit key", "1-bit key"),
     ("two-bit key", "2-bit key"), ("Puzzle number one", "Puzzle #1"), ("Puzzle number two", "Puzzle #2"),
     ("More than nine hundred bitcoin", "More than 900 bitcoin"),
     ("September twenty twenty-four", "September 2024"), ("puzzle sixty-six. Six point six bitcoin", "puzzle 66. 6.6 bitcoin"),
     ("Puzzles sixty-seven to seventy", "Puzzles 67 to 70"),
     ("the twenty-eighth of July", "28 July"), ("puzzle one hundred and thirty-five", "puzzle 135"),
     ("Nineteen minutes later, he posted: it took about five months, on two hundred GPUs. Then: I quit, officially.",
      "19 minutes later, he posted: \"It took about five months, on 200 GPUs.\" Then: \"I quit, officially.\""),
     ("Puzzle seventy-one", "Puzzle 71"), ("about four hundred and twenty-two years", "about 422 years"),
     ("Two to the power of two hundred and fifty-six is a number seventy-eight digits long",
      "2 to the power of 256 is a number 78 digits long"),
     ("two hundred and fifty-six bits", "256 bits"), ("a fifteen-bit key", "a 15-bit key"),
     ("five hundred and twelve times", "512 times"), ("sixty-eight digits", "68 digits"),
     ("eighty-six percent", "86%"), ("six point nine million", "6.9 million"),
     ("the second of December", "2 December"), ("Mount Gox", "Mt. Gox"),
     ("Fifteen years apart", "15 years apart"), ("Cold-card", "Coldcard"), ("authorised", "authorised")]
TEXT = {}
for d in json.load(open(os.path.join(ROOT, "sound/ep008/ep008_lines.json"))):
    t = d["text"]
    for a, b in R:
        t = t.replace(a, b)
    TEXT[d["id"]] = t
TL = json.load(open(os.path.join(ROOT, "graphics/motion/ep008_full.timeline.json")))
OUT = os.path.join(ROOT, "episodes/publish/008-captions-en.srt")
MAX = 84


def _balanced(p):
    """Split a long sentence into the fewest pieces <= MAX, cutting at commas/colons when close to the
    balanced point, otherwise at a space; no short widows."""
    words = p.split(" ")
    k = -(-len(p) // MAX)
    while True:
        target = len(p) / k
        out, cur = [], ""
        for w in words:
            cand = (cur + " " + w).strip()
            if cur and len(cand) > target + 12 and len(out) < k - 1:
                out.append(cur)
                cur = w
            elif cur and cur.endswith((",", ":", ";")) and len(cur) >= target * 0.7 and len(out) < k - 1:
                out.append(cur)
                cur = w
            else:
                cur = cand
        out.append(cur)
        if all(len(x) <= MAX for x in out):
            return out
        k += 1


def chunks(text):
    parts = re.split(r"(?<=[.!?\"])\s+(?=[A-Z\"])", text.strip())
    out = []
    for p in parts:
        out += _balanced(p) if len(p) > MAX else [p]
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= MAX and (len(c) < 30 or len(merged[-1]) < 30):
            merged[-1] = merged[-1] + " " + c
        else:
            merged.append(c)
    return merged


def ts(t):
    t = max(0.0, t)
    h, r = divmod(int(round(t * 1000)), 3600000)
    m, r = divmod(r, 60000)
    s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    voices = [e for e in TL["events"] if e["kind"] == "voice"]
    cues = []
    for e in voices:
        text = TEXT[e["id"]]
        cs = chunks(text)
        total = sum(len(c) for c in cs)
        t = e["t"]
        for c in cs:
            d = e["dur"] * len(c) / total
            cues.append((t, t + d, c))
            t += d
    # no overlaps, small gap
    fixed = []
    for i, (a, b, c) in enumerate(cues):
        if i + 1 < len(cues):
            b = min(b, cues[i + 1][0] - 0.04)
        fixed.append((a, max(b, a + 0.6), c))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        for i, (a, b, c) in enumerate(fixed, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n")
    print(len(fixed), "cues ->", OUT)


if __name__ == "__main__":
    main()
