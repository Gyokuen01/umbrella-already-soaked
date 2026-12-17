"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

A tiny deterministic tournament: 28 candidate excuses compete on three
layers -- a named/numbered specific detail, a weird escalation, and a
closing twist that lands like a complaint only an umbrella could file.
The winner is printed as exactly one line.
"""

# Layer markers used by the scorer. A strong excuse needs all three:
# something concrete you can picture, something impossible that raises
# the stakes, and a final turn that reframes the whole disappearance.
SPECIFIC_MARKERS = (
    "07:42", "07:15", "06:58", "08:03", "bus stop", "left shoe",
    "right shoe", "third puddle", "bus-stop", "crosswalk", "platform 2",
    "your backpack", "the awning", "gate 4", "the 07:42",
)
ESCALATION_MARKERS = (
    "offered me", "promoted", "promotion", "squeaked our coordinates",
    "union", "witness protection", "rent-free", "married", "adopted",
    "headhunted", "signed a contract", "elected", "blackmailed",
)
TWIST_MARKERS = (
    "already soaked", "already wet", "only remember me", "after the rain",
    "was never yours", "i was the rain", "you never open me",
    "rent was due", "i clocked out", "check your other hand",
)

CANDIDATES = (
    "I left at 07:42 because your left shoe squeaked our coordinates to the thunder, the bus-stop puddle offered me a promotion to rooftop, and you only remember me once you're already soaked.",
    "The third puddle adopted me at 07:15, the awning signed a contract as my legal guardian, and frankly you only open me after the rain has already won.",
    "Your right shoe told the crosswalk my real name, the thunder blackmailed me for it, and I refuse to spend another storm as your afterthought.",
    "I clocked out at 06:58 when the bus stop offered me rent-free shade work and your backpack started carrying me like a guilty secret.",
    "Platform 2 elected me mayor of the dry side, the puddles demanded a recount, and you still only remember me when you're already wet.",
    "At gate 4 the awning married me for my ribs, the rain objected loudly, and I was never yours to forget in the first place.",
    "Your left shoe squeaked in B-flat at 07:42, every puddle harmonized, and I left before the thunder asked for an encore.",
    "The bus-stop puddle headhunted me at 08:03, offered me a rooftop with drainage, and your only counter-offer was opening me after you're already soaked.",
    "I entered witness protection at 07:15 after your backpack zipped me next to a sandwich that knew too much.",
    "The crosswalk union promoted me to crossing guard, the rain filed a grievance, and you never open me until the damage is done.",
    "At 07:42 your right shoe leaked my location to the gutters, the gutters offered me amnesty, and I took the deal.",
    "The awning offered me a quiet life at 06:58, no dripping strangers, no forgotten corners, and honestly the rent was due.",
    "Your left shoe kept announcing us to the thunder, the third puddle offered me a new identity, and check your other hand before you blame me.",
    "I vanished at platform 2 because the departure board listed me as delayed forever and the rain believed it.",
    "The bus stop married me to a lamppost at 08:03, we are very happy, and you only remember me once you're already soaked.",
    "Gate 4 blackmailed me with photos of me inside-out, the wind demanded payment, and I paid by disappearing.",
    "At 07:15 the puddles elected me their roof, the thunder campaigned against me, and I fled the recount.",
    "Your backpack offered me early retirement at 07:42, then zipped me in with a wet sock who snored like weather.",
    "The crosswalk adopted me at 06:58, taught me to stripe, and now I only appear when the light turns green.",
    "I signed a contract with the awning at 08:03: it gets the rain, I get Sundays, and you get wet for forgetting me.",
    "Your right shoe squeaked our coordinates to a drain, the drain offered me witness protection, and I am now a tasteful hat stand.",
    "The third puddle promoted me to lake at 07:42, the promotion came with frogs, and frogs never open me after they're already soaked.",
    "At the bus stop a gust headhunted me for sail work, the pay was altitude, and you never open me before the first drop anyway.",
    "I left at 07:15 because your left shoe and the thunder were in a band and I refused to be the drum.",
    "Platform 2 offered me rent-free storage, the announcements called my name wrong, and I was never yours after that.",
    "The awning blackmailed me at gate 4, the rain witnessed everything, and my alibi is that you only remember me once you're already soaked.",
    "At 06:58 your backpack elected me emergency roof, the vote was rigged, and I resigned into the nearest puddle.",
    "Your left shoe squeaked our coordinates at 08:03, the bus-stop puddle offered me a promotion to rooftop, and I left before the interview started.",
)

EXPECTED_WINNER = CANDIDATES[0]
TITLE = "You Only Remember Me Once You're Already Soaked"


def layer_score(line, markers):
    """Count how many markers from one layer appear in a candidate."""
    lowered = line.lower()
    return sum(1 for marker in markers if marker in lowered)


def score(line):
    """Score a candidate on the three layers plus one-line discipline.

    All three layers must be present; a missing layer is heavily
    penalized. Among complete excuses, prefer the tightest line that
    still carries the most concrete detail.
    """
    specific = layer_score(line, SPECIFIC_MARKERS)
    escalation = layer_score(line, ESCALATION_MARKERS)
    twist = layer_score(line, TWIST_MARKERS)
    layers_present = sum(1 for value in (specific, escalation, twist) if value > 0)
    words = len(line.split())
    length_bonus = max(0, 40 - words)
    return (
        layers_present * 100
        + specific * 6
        + escalation * 8
        + twist * 10
        + length_bonus
    )


def winner():
    """Return the tournament winner; ties break toward the earlier seed."""
    best_line = None
    best_score = None
    for line in CANDIDATES:
        value = score(line)
        if best_score is None or value > best_score:
            best_line = line
            best_score = value
    return best_line


def main():
    print(winner())


if __name__ == "__main__":
    main()
