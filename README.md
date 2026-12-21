# Santa's Late Delivery Excuse

[![make.fun · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/rengorengoku-a11y/makefun-santa-late-delivery/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/rengorengoku-a11y/makefun-santa-late-delivery/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

One line Santa says at a door for a late Christmas delivery: a warm,
frazzled, mundane self-own — he napped in the family's shed — ending on
physical proof (Dad's trail-camera photo) landing with a named third party.

## Requirement map

| Requirement | Where it is satisfied |
|---|---|
| Program `main.py` writes one text to `/output/entry.txt` | `main.py`: `main()` writes `LINE` to `entry.txt` in the output directory |
| `MAKEFUN_OUTPUT_DIR` env override, default `/output` | `main.py`: `os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")` |
| UTF-8, 1–140 characters, not only whitespace | `write_text(..., encoding="utf-8")`; the line is 128 characters of spoken text |
| On-topic Santa excuse, clean wording | Santa apologises at the door for being late; no profanity |
| Short setup, fast turn, genuine twist | Shed nap after the mince pies, turned by the trail-camera photo sent to Dad |
| Sounds like Santa: warm / frazzled / sly | "Sorry I'm late, kid—" direct address, sheepish confession |

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
