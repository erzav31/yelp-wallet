# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![entry](https://img.shields.io/badge/entry-one--line-green)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![license](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

Entry for the make.fun competition
[Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
by [@vina-erza](https://make.fun/u/vina-erza).

## Entry

> One star. He bought a $14 oat-milk latte at 2 a.m. and still pays $19.99 a month for a gym he last visited in March — I'd leave him if I had legs.

146 characters, 148 bytes. One line, first-person wallet voice, star-rating
energy, one specific impulse buy ($14 oat-milk latte, 2 a.m.) and one
forgotten subscription ($19.99/month gym, last visited in March).

## How it works

`main.py` writes the entry deterministically to `/output/entry.txt`.
No network, no randomness, no dependencies — the same bytes every run.

```sh
python3 -P -s main.py
cat /output/entry.txt
```
