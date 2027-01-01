"""z3 tools for the symbolic execution and concolic tests.

z3 is the solver shown in Lecture 11 (pip install z3-solver). The conditions
are written as text, so the test files can be opened and run without z3. Only
the tests that call the solver need it.
"""

try:
    import z3
except ImportError:
    z3 = None


def _any_of(value, *choices):
    return z3.Or([value == z3.StringVal(choice) for choice in choices])


def _made_of(value, *ranges):
    letters = [z3.Range(low, high) for low, high in ranges]
    letters = letters[0] if len(letters) == 1 else z3.Union(*letters)
    return z3.InRe(value, z3.Plus(letters))


def _names():
    """Return every name that a condition may use."""
    names = {
        name: getattr(z3, name)
        for name in ("And", "Or", "Not", "If", "Length", "StrToInt")
    }
    names.update(
        one_of=_any_of,
        is_id=lambda text: _made_of(text, ("A", "Z"), ("0", "9")),
        is_word=lambda text: _made_of(text, ("a", "z")),
        is_digits=lambda text: _made_of(text, ("0", "9")),
        # The records in data/sample_data.json.
        known_place=lambda text: _any_of(text, "I1", "I2", "I3", "I4", "I5"),
        known_road=lambda text: _any_of(
            text, "R1", "R2", "R3", "R4", "R5", "R6", "R7"
        ),
        known_incident=lambda text: _any_of(text, "N1", "N2", "N3", "N4"),
    )
    return names


class SymbolicModel:
    """The symbolic version of one function.

    symbols     {name: "Int", "Real", "Bool" or "String"}
    domain      conditions that every input meets (the bounds)
    conditions  {number: z3 condition as text}
    paths       {path name: [1, -2]} means condition 1 is true, then
                condition 2 is false
    """

    def __init__(self, symbols, domain, conditions, paths):
        self.symbols = symbols
        self.domain = domain
        self.conditions = conditions
        self.paths = paths

    def _solver(self):
        names = _names()
        for name, sort in self.symbols.items():
            names[name] = getattr(z3, sort)(name)
        solver = z3.Solver()
        for text in self.domain:
            solver.add(eval(text, names))
        return solver, names

    def _add(self, solver, names, literals):
        for number in literals:
            condition = eval(self.conditions[abs(number)], names)
            solver.add(condition if number > 0 else z3.Not(condition))

    def solve(self, literals):
        """Return inputs that meet the path condition, or None if infeasible.

        1. Declare the symbols. 2. Add the constraints. 3. Ask z3 for a model.
        """
        solver, names = self._solver()
        self._add(solver, names, literals)
        if solver.check() != z3.sat:
            return None
        model = solver.model()
        values = {}
        for name, sort in self.symbols.items():
            value = model.eval(names[name], model_completion=True)
            if sort == "Int":
                values[name] = value.as_long()
            elif sort == "Real":
                values[name] = float(value.as_fraction())
            elif sort == "Bool":
                values[name] = z3.is_true(value)
            else:
                values[name] = value.as_string()
        return values

    def path_of(self, values):
        """Return the name of the one path that these inputs follow."""
        found = []
        for path, literals in self.paths.items():
            solver, names = self._solver()
            self._add(solver, names, literals)
            for name, value in values.items():
                if self.symbols[name] == "Real":
                    value = z3.RealVal(repr(value))
                solver.add(names[name] == value)
            if solver.check() == z3.sat:
                found.append(path)
        if len(found) != 1:
            raise AssertionError(f"{values} follows {len(found)} paths")
        return found[0]

    def missing_branches(self):
        """Return feasible branches that no path in the tree takes.

        The tree is complete when z3 proves every other branch infeasible,
        which gives an empty list.
        """
        missing = []
        for literals in self.paths.values():
            for index, number in enumerate(literals):
                branch = literals[:index] + [-number]
                in_tree = any(
                    other[: len(branch)] == branch
                    for other in self.paths.values()
                )
                if not in_tree and self.solve(branch) is not None:
                    missing.append(branch)
        return missing

    def explore(self, seed):
        """Concolic testing: return {path name: inputs}, starting at seed.

        Follow the path of the concrete inputs, negate one condition at a
        time, solve for new inputs, and repeat until there is no new path.
        """
        explored = {}
        waiting = [seed]
        while waiting:
            values = waiting.pop(0)
            path = self.path_of(values)
            if path in explored:
                continue
            explored[path] = values
            literals = self.paths[path]
            for index in reversed(range(len(literals))):
                solved = self.solve(literals[:index] + [-literals[index]])
                if solved is not None:
                    waiting.append(solved)
        return explored
