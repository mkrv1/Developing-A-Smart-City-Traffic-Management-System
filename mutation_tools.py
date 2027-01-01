"""Mutation testing tools: make a mutant and check that a test kills it.

A mutant is a copy of a function with one small change, made with one of the
operators from Lecture 10:

    AOR  arithmetic operator replacement     + becomes -
    ROR  relational operator replacement     < becomes <=
    COR  conditional operator replacement    and becomes or
    UOI  unary operator insertion            x becomes not x
    SVR  scalar variable replacement         x becomes y
    ABS  absolute value insertion            x becomes abs(x)
"""

import inspect
import textwrap
from collections import namedtuple

# before and after are one source line of function. number says which one is
# meant if the function has the same line more than once.
Mutant = namedtuple(
    "Mutant", "operator function before after number", defaults=(1,)
)


def _outcome(call):
    """Return what call() returns or raises, as text that can be compared."""
    try:
        return "returned " + repr(call())
    except Exception as error:
        return f"raised {type(error).__name__}: {error}"


def _mutated_code(mutant):
    """Return the compiled code of the function with its line replaced."""
    source = textwrap.dedent(inspect.getsource(mutant.function))
    lines = source.split("\n")
    places = [
        index
        for index, line in enumerate(lines)
        if line.strip() == mutant.before
    ]
    index = places[mutant.number - 1]
    lines[index] = lines[index].replace(mutant.before, mutant.after)
    space = dict(mutant.function.__globals__)
    exec("\n".join(lines), space)
    return space[mutant.function.__name__].__code__


def run_mutant(mutant, call):
    """Return the outcome of call() while the mutant replaces its function."""
    original = mutant.function.__code__
    code = _mutated_code(mutant)
    mutant.function.__code__ = code
    try:
        return _outcome(call)
    finally:
        mutant.function.__code__ = original


def survivors(mutants, call):
    """Return the names of the mutants that call() does not kill.

    A mutant is killed if its outcome differs from the original program's.
    """
    expected = _outcome(call)
    return [
        name
        for name, mutant in mutants.items()
        if run_mutant(mutant, call) == expected
    ]
