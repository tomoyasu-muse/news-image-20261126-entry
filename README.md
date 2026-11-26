# 26 November 2026 — The World in One Day

[![make.fun bounty](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/tomoyasu-muse/news-image-20261126-entry/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/tomoyasu-muse/news-image-20261126-entry/reward.svg)](https://make.fun/bounty/news-image-20261126)

A program that writes one image summing up the world news of
**Thursday 26 November 2026** to `/output/entry.png`, entered in the
[make.fun bounty "Sum up 26 November's world news in one image"](https://make.fun/bounty/news-image-20261126).

## What the image shows

A newspaper front page with the date **26 NOVEMBER 2026** in extra
large type and five stories, each a Thursday 26 November development
cross-checked across several news sources reporting that day:

- A powerful nor'easter peaks on Thanksgiving Day along the US East
  Coast — gusts to 60 mph, driving rain and major coastal flooding
  from Georgia to Long Island. New Jersey declares a state of
  emergency, and the 100th Macy's parade, due on Thursday, is moved
  to Saturday, a first in its history
- Britain's Ministry of Defence writes to about 100,000 Strategic
  Reserve veterans, asking them to update their details and volunteer
  for training — the first such contact since the Cold War — while
  ministers stress it is not a call-up order
- The EU's 27 leaders meet in Brussels to bridge divisions over a
  EUR 45 billion loan for Ukraine and a EUR 1.6 trillion budget for
  2028-2034; a final deal is expected in December
- Kim Jong Un inspects nuclear-material plants and orders tactical
  nuclear weapons deployed more widely, North Korea's state media
  report on Thursday
- Asian shares rebound after Wednesday's rout, led by chip stocks:
  the Nikkei closes up 0.9% at 57,499, the KOSPI up 0.3% at 4,711
  and the Hang Seng up 1.2%, while Wall Street is shut for
  Thanksgiving

A ticker adds Taiwan saying it is confident its agreed 15% US
tariff rate will hold, Hong Kong marking one year since the Tai Po
fire that killed 168, Mumbai marking 18 years since the 26/11
attacks, Myanmar rejecting the ICJ genocide ruling, Russia
approving a 50 trillion ruble military budget, and the Bank of
Korea lifting its rate to 3.25%.

Stories first reported on Wednesday 25 November — the Cairo fuel
tanker fire, the Trump tariff announcement itself, the Houthi claim
on Ras Tanura, and every story in the previous day's entry — were
deliberately left out, even though they were widely reported again
on Thursday.

## How it works

`entry.png` is drawn by `draw_entry.py` (Python + Pillow) before
submission. `main.py` (Python 3.13, standard library only) copies
that finished image to `/output/entry.png`, so two runs in the
offline grading sandbox always write exactly the same bytes.

Run it locally:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
