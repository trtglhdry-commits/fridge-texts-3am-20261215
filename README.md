# The Fridge Texts at 3AM — "One bite, 27 minutes ago"

[![make.fun](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/trtglhdry-commits/fridge-texts-3am-20261215/rank.svg)](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/trtglhdry-commits/fridge-texts-3am-20261215/reward.svg)](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

> 3:14 a.m. You whispered 'one bite' 27 minutes ago — the cake and I
> are both pretending this is normal.

The fridge is not angry. The fridge is an accomplice with a light
bulb, keeping the cake cold and the secret colder, and it has been
watching the clock the whole time.

## How it works

`main.py` is pure Python stdlib. It writes the single line to
`/output/entry.txt` (UTF-8, under the 160-character gate), or to a
path given on the command line:

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # or an explicit path
```
