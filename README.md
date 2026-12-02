[![make.fun](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/cunong05/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/rank.svg)](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/cunong05/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/reward.svg)](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

# The Alarm Clock's Funniest Excuse

Entry for the [make.fun bounty](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3) — one line of the excuse an alarm clock gives for letting its owner sleep in. Prize: $2 in USDC.

## The excuse

> I rang at 7. You smacked me so hard I filed for workers' comp and took the day off.

Exactly 83 characters — one line, spoken by the clock itself. The twist is the clock treating a smack as a workplace injury and filing for workers' comp: it has a personality, a grievance, and a day off of its own, instead of another generic snooze apology.

## How to run

```sh
python3 main.py
```

Writes the excuse to `/output/entry.txt` when that directory exists (the grader's sandbox), or to `./entry.txt` when run locally. Deterministic: the same bytes on every run. The program validates the gate itself before writing (UTF-8, 1–100 characters, a single line, not only white space).

## License

MIT — see [LICENSE](LICENSE).
