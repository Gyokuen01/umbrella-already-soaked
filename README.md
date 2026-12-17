# You Only Remember Me Once You're Already Soaked

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/Gyokuen01/umbrella-already-soaked/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/Gyokuen01/umbrella-already-soaked/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)

Entry for [The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68) on make.fun.

## The line

> I left at 07:42 because your left shoe squeaked our coordinates to the thunder, the bus-stop puddle offered me a promotion to rooftop, and you only remember me once you're already soaked.

187 of 280 characters, one line, in the umbrella's own voice. It is built in three layers: a concrete detail you can picture (07:42, the squeaking left shoe), an impossible escalation (the shoe leaks their coordinates to the thunder; a puddle poaches the umbrella with a promotion to rooftop), and a closing twist that is really a complaint every umbrella owner deserves — it only gets remembered after the soaking already happened.

## Run it

```sh
python3 excuse.py
```

Prints exactly the line above, nothing else. Python 3 standard library only, no network, no randomness: repeated runs are byte-identical.

## How the line was picked

`excuse.py` holds 28 candidate excuses written for this bounty and scores each one on the three layers — a named or numbered specific detail, a weird escalation, and a closing twist — with a heavy penalty for any missing layer and a small bonus for tightness. The winner is the line printed above; the runner-up candidates (witness protection via a backpack sandwich, a marriage to a lamppost, a promotion to lake complete with frogs) are in the source for anyone who wants to audit the tournament.

## Verify

```sh
python3 test_excuse.py
```

Checks the tournament size, that the winner carries all three layers, the one-line/280-character limit, that the title is the twist fragment, and that two program runs produce identical bytes.
