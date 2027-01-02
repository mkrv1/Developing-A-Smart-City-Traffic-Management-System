# Developing-A-Smart-City-Traffic-Management-System

A text-based Python backend for roads, traffic, incidents and route suggestions.
Data is stored in a JSON text file. There is no GUI and no database.

Repository: https://github.com/mkrv1/Developing-A-Smart-City-Traffic-Management-System

## Requirements

- Python 3.9 or newer
- PyCharm
- Nothing else to run the application. The testing tools are `coverage`, `z3-solver` and `pytest` (`requirements.txt`).

## Open the project in PyCharm

1. Right-click the `.zip` file and choose **Extract All**. Do not open the project from inside the zip.
2. In PyCharm choose **File > Open** and select the extracted folder that contains `main.py`.
3. Choose **File > Settings > Project > Python Interpreter** and select a Python 3 interpreter.
4. Open the PyCharm **Terminal**. It should start in the folder that contains `main.py`.
5. Install the testing tools: `python -m pip install -r requirements.txt`.

If `python` is not found on Windows, use `py` instead.

## Run the application

```
python main.py
```

You can also right-click `main.py` and choose **Run**.

| Option | What it does | Example input |
|---|---|---|
| 1 | Add a traffic update | `R6`, `high`, blank (= now) |
| 2 | Report an incident | `N5`, `R3`, `Burst water main`, `high` |
| 3 | View congestion summary | none |
| 4 | Suggest a route and an alternative | `I1`, `I4` |
| 5 | Exit | none |

The first run starts from `data/sample_data.json`. Changes are saved to `data/traffic_data.json`.
Delete `data/traffic_data.json` to start again from the sample data.

The road, incident-management and ranking functions that have no menu option are used from Python, for example in the PyCharm **Python Console**:

```python
from traffic_app import storage, roads, traffic, incidents
data = storage.load_data("data/sample_data.json")
roads.filter_roads(data, "I1", max_distance=3)
traffic.rank_congested_roads(data, 3)
incidents.incident_priority(data, "N2")
```

## Run the tests

All techniques, one at a time, with test counts and coverage:

```
python run_tests.py
python run_tests.py mkrv1
```

One technique of one member:

```
python -m unittest discover -s mkrv1/test/blackbox/category_partition -t . -v
```

One test file:

```
python -m unittest mkrv1.test.blackbox.category_partition.test_add_road -v
```

In PyCharm you can also right-click a technique folder or a test file and choose **Run**.

| User ID | Tests these files |
|---|---|
| `mkrv1` | `traffic_app/roads.py`, `traffic_app/storage.py` |
| `cbm13` | `traffic_app/traffic.py` |
| `mg600` | `traffic_app/incidents.py` |
| `spn17` | `traffic_app/routes.py`, `traffic_app/menu.py`, `main.py` |

| Technique folder | Taught in | Tool |
|---|---|---|
| `blackbox/equivalence_partitioning` | Lecture 8, Lab 8 | unittest |
| `blackbox/boundary_value_analysis` | Lecture 8, Lab 8 | unittest |
| `blackbox/category_partition` | Lecture 8, Lab 8 | TSLgenerator, unittest |
| `blackbox/random_testing` | Lecture 9, Lab 9 | unittest with a fixed seed, Pynguin |
| `whitebox/statement_testing` | Lecture 10, Lab 10 | unittest, coverage.py |
| `whitebox/branch_testing` | Lecture 10, Lab 10 | unittest, coverage.py |
| `whitebox/condition_testing` | Lecture 9, Lab 9 | unittest |
| `whitebox/loop_testing` | Lecture 9, Lab 9 | unittest |
| `whitebox/mutation_testing` | Lecture 10, Lab 10 | `mutation_tools.py`, Pynguin |
| `whitebox/symbolic_execution` | Lecture 11, research component | z3 |
| `whitebox/concolic_testing` | research component (named in Lecture 11) | z3 |

Every technique folder has a README that says how the technique is used. Every test states its technique, tool, function, expected result and actual result. The actual results were recorded when the tests were written.

A technique folder has one file per function. Two techniques do not fit every function:

- Condition testing: `add_road`, `list_roads`, `empty_data`, `report_incident`, `list_incidents` and `main` have no conditions of their own.
- Loop testing: `validate_level` and `read_choice` have no loop, and call no function with one.

### Line and branch coverage of one technique

```
python -m coverage run --branch --source=traffic_app -m unittest discover -s cbm13/test/whitebox/branch_testing -t .
python -m coverage report -m
python -m coverage html
```

Then open `htmlcov/index.html`.

### TSLgenerator (category partition)

The specifications and the frames made from them are in `<user_id>/test/blackbox/category_partition/tsl/`. On the Linux lab computer:

```
cd mkrv1/test/blackbox/category_partition/tsl
/usr/local/tslgenerator/bin/TSLgenerator-linux -s add_road
```

TSLgenerator is installed only on the Linux lab computer. To run it on your own computer, download the program for your system from the `Binaries` folder of https://github.com/alexorso/tslgenerator into the `tsl` folder, then run:

```
.\TSLgenerator-win8.exe -s add_road
```

On an Intel Mac, use `chmod +x TSLgenerator-mac` and then `./TSLgenerator-mac -s add_road`. Delete the program from the `tsl` folder afterwards. You do not need TSLgenerator to run the tests, because the frames are already saved in the `.tsl` files.

### Pynguin (random and mutation testing)

The `*_pynguin_test.py` files are Pynguin's own output and were not edited. Run them with pytest:

```
python -m pytest mkrv1/test/blackbox/random_testing -q
```

`xfailed` in the result is not a failure. It marks a call with random junk that Pynguin expects to raise an error.

To generate them again, use Linux and Python 3.10 or newer, in a virtual environment and in an empty folder, because Pynguin runs the code with random values:

```
python -m pip install pynguin
PYNGUIN_DANGER_AWARE=1 PYTHONHASHSEED=0 pynguin --project-path <project folder> --output-path ./pynguin-results --module-name traffic_app.roads --algorithm RANDOM --assertion_generation NONE --seed 0 --maximum_iterations 60 --maximum_search_time 240 --coverage-metrics BRANCH --create-coverage-report True -v
```

For the mutation testing files, change `NONE` to `MUTATION_ANALYSIS`. `storage` and `menu` are left out: Pynguin would write files with random names and wait for typed input.

## Layout

- `main.py`: starts the application
- `traffic_app/roads.py`: roads and intersections
- `traffic_app/traffic.py`: traffic updates and congestion
- `traffic_app/incidents.py`: incidents, priority and route penalty
- `traffic_app/routes.py`: route search and scoring
- `traffic_app/menu.py`: text menu
- `traffic_app/storage.py`: loads and saves the JSON file
- `data/sample_data.json`: example data
- `<user_id>/test/`: each member's tests, one folder per technique, one file per function
- `testing_helpers.py`: test data builders and the path recorder used by the symbolic and concolic tests
- `symbolic_tools.py`: z3 solver for path conditions, and the concolic search
- `mutation_tools.py`: makes a mutant and checks that a test kills it
- `run_tests.py`: runs every technique separately and shows coverage
- `docs/data-formats.md`: record formats and shared rules
- `docs/planning.md`, `docs/splitwork.md`: user stories and owners
