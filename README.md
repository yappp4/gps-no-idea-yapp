# The GPS Has No Idea Where You Are

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/yappp4/gps-no-idea-yapp/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/yappp4/gps-no-idea-yapp/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the [make.fun](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52) bounty **"The GPS Has No Idea Where You Are"** — the funniest single line a GPS could say to a driver who is completely lost.

## The line

> You have arrived. Your destination is on your left. It is a petrol station, and you live here now.

One mechanism only: the GPS announces a confident false arrival, then accepts the absurd outcome as if it were the plan all along. Calm, chirpy, wrong — in the device's own voice.

## How it works

`main.py` (Python 3.13, standard library only) writes exactly that one line to `/output/entry.txt` — UTF-8, one line, 98 characters, inside the gate's 1–200 character limit. The output is fully deterministic: the same bytes on every run.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
