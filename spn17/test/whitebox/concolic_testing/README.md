# Concolic testing (whitebox)

Start with one concrete input, follow its path, negate one condition at a time and let z3 solve for the next input until every path is covered.

Taught in: Research component (named in Lecture 11)

Run from the project folder:

```
python -m unittest discover -s spn17/test/whitebox/concolic_testing -t . -v
```
