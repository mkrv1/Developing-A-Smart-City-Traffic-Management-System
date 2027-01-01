# Shared data formats and rules

Agree these as a team before anyone codes. Every member's functions rely on them.

## The `data` dict

```python
{"intersections": [...], "roads": [...], "traffic": [...], "incidents": [...]}
```

Load and save it only with `traffic_app/storage.py` (`load_data`, `save_data`). Only the menu does this.

## Records

| Record | Fields | Example |
|---|---|---|
| Intersection | `id` (text), `name` (text) | `{"id": "I1", "name": "Station"}` |
| Road | `id`, `name`, `start` (intersection id), `end` (intersection id), `distance` (km, number > 0, at most 100) | `{"id": "R1", "name": "Station Road", "start": "I1", "end": "I2", "distance": 1.2}` |
| Traffic update | `road_id`, `level`, `updated_at` (ISO text) | `{"road_id": "R1", "level": "high", "updated_at": "2026-12-31T09:00:00"}` |
| Incident | `id`, `road_id`, `description` (5-200 chars), `severity`, `active` (true/false) | `{"id": "N1", "road_id": "R1", "description": "Broken-down car", "severity": "medium", "active": true}` |

A road can have many traffic records. Its **latest** record (largest `updated_at`) is its current level.

## Values

| Value | Allowed | Numbers used in calculations |
|---|---|---|
| Traffic `level` | `low`, `medium`, `high` | score 1 / 2 / 3; route factor 1.0 / 1.5 / 2.0 (no data = 1.0) |
| Incident `severity` | `low`, `medium`, `high` | weight 1 / 2 / 3; route penalty +0.5 km / +1.0 km / road blocked |

## Coding rules

- Feature functions change `data` in memory and return a result. They never read or write files.
- Bad input: `raise ValueError("clear message for the operator")`. The menu catches it and prints the message.
- "Find" style functions return `None` when nothing is found.
- Times: ISO text such as `2026-12-31T09:00:00`, read with `datetime.fromisoformat`.
- Every function gets tests in its owner's folder: `<user_id>/test/blackbox/<technique>/` and `<user_id>/test/whitebox/<technique>/`.

## Details fixed while implementing

- Times must not include a time zone. Mixed times cannot be compared.
- If two traffic records for a road have the same time, the one recorded last is the latest.
- `score_route` raises `ValueError` for a blocked road. `find_routes` never returns one.
- `find_routes` lists routes with fewer roads first.

## Sample data (`data/sample_data.json`)

5 intersections, 7 roads, 6 traffic records and 4 incidents, chosen so tests have something to find:

- R1 has two traffic records (latest is `medium`). R6 and R7 have none.
- N2 is an active **high** incident on R4, so R4 is blocked for routing.
- N3 is resolved. N1 and N4 are active.
- I1 to I5 can be reached several ways (for example R1+R2, R3, R7+R6), so routing has alternatives.
