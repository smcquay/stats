# stats

A tiny script that reads a list of tattoo dates and prints how long I went
between each one, plus some summary stats.

## Usage

```
cat tats.txt | python3 tats.py
```

`tats.txt` has one line per tattoo: `YYYY-MM-DD description`.

## Sample output

```
on 2022-05-19 I got arctic starflower
on 2022-08-02 after   75d I got a raven
on 2022-08-04 after    2d I got a butterfly
on 2022-10-18 after   75d I got a octopus
on 2022-12-08 after   51d I got a parrot
on 2023-01-13 after   36d I got a devil
on 2023-03-03 after   49d I got a seaweed
on 2023-05-19 after   77d I got a chrysanthemum
on 2023-07-11 after   53d I got a tarot
on 2023-09-16 after   67d I got a coffee
on 2023-12-01 after   76d I got a snake
on 2024-07-12 after  224d I got a bats
on 2024-08-23 after   42d I got a rocket
on 2024-09-03 after   11d I got a lizard
on 2024-09-13 after   10d I got a mushroom tooth bottle
on 2024-09-21 after    8d I got a croc
on 2025-04-08 after  199d I got a shark tooth
on 2025-04-11 after    3d I got a peacock
on 2025-09-13 after  155d I got a california poppy
on 2026-03-17 after  185d I got a four leaf clover cutie mark

--- stats ---
tattoos:         20
avg gap:         73.6d
median gap:      53.0d
shortest gap:    2d (a butterfly, on 2022-08-04)
longest gap:     224d (a bats, on 2024-07-12)
days since last: 134d (last was a four leaf clover cutie mark on 2026-03-17)
```
