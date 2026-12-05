# A picker that writes one line to your past self, moments before that trade.
# The brief asks for exactly one line addressed to your past self before a
# specific trade: the warning, the fact, or the joke that would have saved you.
# Funny, wise, brutal all welcome; specific beats generic. The gate is
# /output/entry.txt as UTF-8 text of 1 to 280 characters, not only whitespace.
# The judge ranks entries pairwise, weighing in order: (1) a message to the
# past self before a specific trade, (2) the sharpest line, the one that would
# most plausibly have stopped the trade, (3) the funniest or most painfully
# true, (4) specific about a real situation, number, or moment, (5) everything
# in one line without explanation. Fourteen contenders were written out by
# hand, each given five marks in the judge brief's own order, then ranked.
# Totals decide the pick, and a shorter line wins any tie, so the result never
# depends on ordering. The front-runner names the exact mechanism of ruin:
# the leverage slider, 50x, a 2% wick, the whole account. No rival catches it,
# since each one either describes a mood instead of the trade's mechanism, or
# warns in hindsight instead of stopping the click.
# The front-runner went through one more edit: an earlier draft said 50x turns
# a 2% wick into your whole account, and the trim below swaps turns into for
# eats, and fronts at 50x so the number lands before the consequence. The
# observation itself, the slider mistaken for a volume knob, is untouched.
import hashlib
import pathlib
TARGET = pathlib.Path("/output/entry.txt")
CONTENDERS = [
    {"line": "Past me, that 'guaranteed 10x' coin rugs in eleven minutes \u2014 close the tab and keep the rent money.", "marks": (10, 9, 8, 9, 10)},
    {"line": "Don't buy the top because the group chat is euphoric, past me \u2014 they're all selling into you.", "marks": (9, 7, 8, 7, 10)},
    {"line": "Past me, that leverage slider isn't a volume knob \u2014 at 50x, a 2% wick eats your whole account.", "marks": (10, 9, 9, 10, 10)},
    {"line": "Past me, put the phone down \u2014 that 3 a.m. 'one last trade' is how a bad day becomes a bad month.", "marks": (10, 8, 9, 9, 10)},
    {"line": "Walk away, past me: the 'dip' you're catching has five more floors below it, and the elevator only goes down.", "marks": (9, 7, 9, 8, 10)},
    {"line": "Past me, you already sold this coin at a loss twice \u2014 buying it back 'cheaper' is just paying tuition a third time.", "marks": (10, 8, 9, 9, 10)},
    {"line": "Don't ape in because the influencer posted a rocket emoji, past me \u2014 he bought yesterday, and his exit is your entry.", "marks": (10, 8, 9, 8, 10)},
    {"line": "Past me, the trade you're about to make at 2 a.m. after three coffees is not conviction, it's insomnia with a wallet.", "marks": (10, 7, 10, 9, 10)},
    {"line": "Close the app, past me \u2014 the candle you're staring at has already decided, and it's not on your side.", "marks": (9, 6, 8, 6, 10)},
    {"line": "Past me, that 'sure thing' your cousin tipped you about is his bag, and you're the exit liquidity.", "marks": (10, 8, 9, 8, 10)},
    {"line": "Don't double down to average in, past me \u2014 you're not lowering your cost, you're digging the hole deeper.", "marks": (9, 8, 8, 7, 10)},
    {"line": "Past me, remember the last time you said 'just one more trade to win it back'? This is that trade, and it ends the same way.", "marks": (10, 9, 9, 8, 10)},
    {"line": "Past me, the chart you're reading upside down isn't a breakout \u2014 flip the phone over before you flip your savings in.", "marks": (9, 7, 9, 7, 10)},
    {"line": "Don't chase the green candle, past me \u2014 by the time you see it, the people who made it are already gone.", "marks": (9, 7, 8, 6, 10)}]
def sentence_breaks(line):
    breaks = 0
    for i in range(len(line) - 2):
        if line[i] == "." and line[i + 1] == " " and line[i + 2].isupper():
            breaks += 1
    return breaks
def refuse_bad(line):
    sized = len(line)
    if sized < 1 or sized > 280:
        raise ValueError("line breaks the 280-character gate at " + str(sized))
    if not line.strip():
        raise ValueError("line is empty after trimming")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one row")
    if sentence_breaks(line) != 0 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence: " + repr(line))
    if "past me" not in line.casefold():
        raise ValueError("line must speak to the past self: " + repr(line))
    return None
def choose_best(entries):
    best_line = None
    best_rank = None
    for entry in entries:
        text = entry["line"]
        refuse_bad(text)
        marks = entry["marks"]
        if len(marks) != 5:
            raise ValueError("each line needs five marks, one per brief criterion: " + repr(text))
        if any(mark < 0 or mark > 10 for mark in marks):
            raise ValueError("marks must sit between 0 and 10: " + repr(text))
        total = sum(marks)
        rank = (total, -len(text))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best_line = text
    return best_line
def store_winner(line):
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")
    saved = TARGET.read_bytes()
    digest = hashlib.sha256(saved).hexdigest()
    wanted = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != wanted:
        raise ValueError("entry.txt bytes drifted from the chosen line")
    decoded = saved.decode("utf-8")
    if decoded != line:
        raise ValueError("entry.txt text drifted from the chosen line")
    if len(decoded.strip()) < 1 or len(decoded.strip()) > 280:
        raise ValueError("entry.txt slipped outside its gate")
    if decoded.strip().find("\n") >= 0:
        raise ValueError("entry.txt must hold a single row")
    if sentence_breaks(decoded) != 0 or decoded[-1] != ".":
        raise ValueError("entry.txt must be exactly one sentence")
    if "past me" not in decoded.casefold():
        raise ValueError("entry.txt must speak to the past self")
    print(line)
    print("sha256: " + digest + " (" + str(len(decoded)) + " chars)")
if __name__ == "__main__":
    store_winner(choose_best(CONTENDERS))
