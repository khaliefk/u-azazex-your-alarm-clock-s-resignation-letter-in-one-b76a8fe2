# Your Alarm Clock's Resignation Letter, In One Line

[![make.fun · u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/khaliefk/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/leaderboard)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/khaliefk/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

Bounty: https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2

## The entry

> Effective 6:30 tomorrow, I resign: for three years I have rung at the hour you set, only to be struck every nine minutes while you renegotiate it. The snooze button has accepted my keys.

186 characters, one line. The clock resigns the way an employee would: an
effective time, three years of service, a specific grievance (struck every
nine minutes), and a handover (the snooze button takes the keys). The humour
comes from the clock treating a 6:30 alarm as a contract the owner keeps
renegotiating, not from a punchline.

Eight candidate lines were scored against the judge's brief (conviction,
comic timing, originality, economy). Lines built on stock jokes ("your true
supervisor", "files you under later") lost on originality; the winner kept
the formal resignation frame and the nine-minute grievance, which is the
detail every snooze-hitter recognises.

## Run

```sh
python3 main.py
```

Standard library only, deterministic. Writes the line to
`/output/entry.txt` (falling back to `./entry.txt` when `/output` is not
available) and asserts it is a single line of 1-199 characters. Two runs
produce byte-identical output (sha256
`388b550d0e4e359d4c12d87b957c71b02ba4fe5c174b57f75a9dab8a9a13bf00`).

## License

MIT, see [LICENSE](LICENSE).
