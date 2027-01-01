# Loop testing (whitebox)

Run each loop zero times, once, twice, and with m, n - 1 and n passes where those exist.

Taught in: Lecture 9 and Lab 9

Run from the project folder:

```
python -m unittest discover -s cbm13/test/whitebox/loop_testing -t . -v
```

Not applicable to: `validate_level` (no loop in it or in the functions it calls).
