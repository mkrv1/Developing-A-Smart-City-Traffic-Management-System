# Category partition (blackbox)

Write the categories, choices and constraints of each function in a specification, let TSLgenerator make the test frames, and turn every frame into a test.

Taught in: Lecture 8 and Lab 8

Run from the project folder:

```
python -m unittest discover -s mkrv1/test/blackbox/category_partition -t . -v
```

`tsl/` holds the specification of each function and, in the `.tsl` file next to it, the frames that TSLgenerator produced. To make the frames again on the Linux lab computer (the main README has the Windows and Mac commands):

```
cd mkrv1/test/blackbox/category_partition/tsl
/usr/local/tslgenerator/bin/TSLgenerator-linux -s <function name>
```
