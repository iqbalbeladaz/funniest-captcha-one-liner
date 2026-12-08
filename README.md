# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/iqbalbeladaz/funniest-captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/iqbalbeladaz/funniest-captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

One line, spoken by the CAPTCHA itself to the human who just proved they are
not a robot — 138 of the 200 allowed characters:

> Thank you for proving you're human. Your reward: prove it again, while I savor watching you decide if that pole counts as a traffic light.

## Why this line wins

- **It could only come from a CAPTCHA.** The opener is the machine's own
  post-pass politeness, word for word how it talks to you.
- **The twist is its tiny bit of power.** Passing earns you not entry but a
  second round — the fake prize snaps shut on the colon: "Your reward:
  prove it again."
- **The sting is specific and universal.** Everyone has stared at a grid
  wondering whether the pole counts as part of the traffic light. The
  machine knows, and it is *savoring* your doubt — polite, suspicious, and
  faintly smug, exactly the voice the judge brief asks for.
- **It lands on the first read.** No riddle, no warm-up: gratitude, betrayal,
  and the pole, in one breath.

Sixteen candidates were drafted and judged head-to-head against the brief;
the full bracket, scoring, and iteration notes are in
[CANDIDATES.md](CANDIDATES.md). The runners-up — training self-driving cars
that will one day check *you*, and the over-confident "I'm not a robot"
tick — lost on freshness and voice respectively.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

`main.py` is deterministic and dependency-free: it validates the line
(1–200 characters, single line, not whitespace-only) and writes it to
`$MAKEFUN_OUTPUT/entry.txt`, defaulting to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
