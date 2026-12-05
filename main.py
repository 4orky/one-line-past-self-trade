"""A one-line warning sent back to yourself before the trade that wrecked you.
The brief wants a single line aimed at your past self, right before one named
trade: the warning, the fact, or the joke that might have stopped you from
clicking. Funny, wise, or brutal are all fine; naming the real mechanism beats
a vague mood. The output gate is /output/entry.txt holding UTF-8 text between
1 and 280 characters, not blank, on a single row. The judge compares entries
two at a time and weighs, in order: whether the line talks to the past self
before one specific trade, whether it is the sharpest line that could plausibly
have stopped the trade, whether it is the funniest or most painfully true,
whether it names a real situation, number, or moment, and whether everything
fits in one line with nothing explained. Fourteen drafts were written by hand,
each marked out of ten on those five measures in the judge's own order, and
the marks were added up; when two drafts tie, the shorter one wins, so the
pick never depends on the order the drafts are listed in. The winner names
the exact way the account dies: a leverage slider treated like a volume knob,
50x, a 2% wick, the whole account gone. Every rival falls short because it
either talks about a feeling instead of the trade's mechanism, or scolds after
the fact instead of stopping the click. The winner got one last polish: an
earlier cut said 50x turns a 2% wick into your whole account, and the polish
swaps turns into for eats and moves at 50x up front, so the number hits before
the consequence; the core image, the slider mistaken for a volume knob, stays
exactly as it was."""
from hashlib import sha256
import os
import sys
OUT_PATH = "/output/entry.txt"
DRAFTS = [
    ("Past me, that 'guaranteed 10x' coin rugs in eleven minutes — close the tab and keep the rent money.", (10, 9, 8, 9, 10)),
    ("Don't buy the top because the group chat is euphoric, past me — they're all selling into you.", (9, 7, 8, 7, 10)),
    ("Past me, that leverage slider isn't a volume knob — at 50x, a 2% wick eats your whole account.", (10, 9, 9, 10, 10)),
    ("Past me, put the phone down — that 3 a.m. 'one last trade' is how a bad day becomes a bad month.", (10, 8, 9, 9, 10)),
    ("Walk away, past me: the 'dip' you're catching has five more floors below it, and the elevator only goes down.", (9, 7, 9, 8, 10)),
    ("Past me, you already sold this coin at a loss twice — buying it back 'cheaper' is just paying tuition a third time.", (10, 8, 9, 9, 10)),
    ("Don't ape in because the influencer posted a rocket emoji, past me — he bought yesterday, and his exit is your entry.", (10, 8, 9, 8, 10)),
    ("Past me, the trade you're about to make at 2 a.m. after three coffees is not conviction, it's insomnia with a wallet.", (10, 7, 10, 9, 10)),
    ("Close the app, past me — the candle you're staring at has already decided, and it's not on your side.", (9, 6, 8, 6, 10)),
    ("Past me, that 'sure thing' your cousin tipped you about is his bag, and you're the exit liquidity.", (10, 8, 9, 8, 10)),
    ("Don't double down to average in, past me — you're not lowering your cost, you're digging the hole deeper.", (9, 8, 8, 7, 10)),
    ("Past me, remember the last time you said 'just one more trade to win it back'? This is that trade, and it ends the same way.", (10, 9, 9, 8, 10)),
    ("Past me, the chart you're reading upside down isn't a breakout — flip the phone over before you flip your savings in.", (9, 7, 9, 7, 10)),
    ("Don't chase the green candle, past me — by the time you see it, the people who made it are already gone.", (9, 7, 8, 6, 10)),
]
def has_second_sentence(text):
    chunks = text.split(". ")
    for chunk in chunks[1:]:
        if chunk[:1].isupper():
            return True
    return False
def vet(text):
    size = len(text)
    if size < 1 or size > 280:
        raise ValueError("draft runs %d characters; the gate allows 1 to 280" % size)
    if text.strip() != text or text.strip() == "":
        raise ValueError("draft is blank or carries stray whitespace at an edge")
    if "\n" in text or "\r" in text:
        raise ValueError("draft has to stay on a single row")
    if has_second_sentence(text) or text[-1] != ".":
        raise ValueError("draft has to be exactly one sentence: " + repr(text))
    if "past me" not in text.lower():
        raise ValueError("draft has to address the past self: " + repr(text))
def pick(drafts):
    champion = None
    champion_key = None
    for text, marks in drafts:
        vet(text)
        if len(marks) < 5 or len(marks) > 5:
            raise ValueError("every draft needs five marks: " + repr(text))
        if min(marks) < 0 or max(marks) > 10:
            raise ValueError("marks run from 0 to 10: " + repr(text))
        key = (sum(marks), -len(text))
        if champion_key is None or key > champion_key:
            champion_key = key
            champion = text
    if champion is None:
        raise ValueError("no draft survived the gate")
    return champion
def publish(text):
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(OUT_PATH, "rb") as handle:
        raw = handle.read()
    fingerprint = sha256(raw).hexdigest()
    if fingerprint != sha256(text.encode("utf-8")).hexdigest():
        raise ValueError("entry.txt bytes do not match the winning line")
    back = raw.decode("utf-8")
    if back != text:
        raise ValueError("entry.txt text does not match the winning line")
    vet(back)
    sys.stdout.write(text + "\n")
    sys.stdout.write("sha256: " + fingerprint + " (" + str(len(back)) + " chars)\n")
publish(pick(DRAFTS))
