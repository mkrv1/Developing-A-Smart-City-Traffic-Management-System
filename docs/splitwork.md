
## Team

| Member | Name | GitHub / user ID | Test folder | Area |
|---|---|---|---|---|
| A | Manoj Kumar Reddy Vancha (team lead) | mkrv1 | `mkrv1/test/` | Roads and intersections |
| B | Chinna Babu Mekala | cbm13 | `cbm13/test/` | Traffic updates and congestion |
| C | Mohan Gullipalli | mg600 | `mg600/test/` | Incidents |
| D | Shiva Prasad Naragoni | spn17 | `spn17/test/` | Route suggestions and menu |

## Shared work

| Task | Owner | Status |
|---|---|---|
| Agree JSON formats (road, intersection, traffic update, incident) | | |
| `traffic_app/storage.py`: load and save JSON | | |
| GitHub Project board and one issue per story | | |
| README: how to unzip, open in PyCharm, run the app and every test package | | |

## Member A: Manoj Kumar Reddy Vancha (mkrv1)

| # | Sprint | Story | Function | Issue | Branch | Points | Start | End | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Add a road | `traffic_app.roads.add_road` | | | | | | |
| 2 | 1 | List all roads | `traffic_app.roads.list_roads` | | | | | | |
| 3 | 1 | Find a road by ID | `traffic_app.roads.find_road` | | | | | | |
| 13 | 2 | Add an intersection | `traffic_app.roads.add_intersection` | | | | | | |
| 14 | 2 | Connect a road to two intersections | `traffic_app.roads.connect_road` | | | | | | |
| 15 | 2 | Reject duplicate or invalid road data | `traffic_app.roads.validate_road` | | | | | | |
| 25 | 3 | Update a road's details | `traffic_app.roads.update_road` | | | | | | |
| 26 | 3 | Delete a road only if it is unused | `traffic_app.roads.delete_road` | | | | | | |
| 27 | 3 | Filter roads by intersection or distance | `traffic_app.roads.filter_roads` | | | | | | |

## Member B: Chinna Babu Mekala (cbm13)

| # | Sprint | Story | Function | Issue | Branch | Points | Start | End | Status |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 1 | Record a traffic update | `traffic_app.traffic.record_traffic` | | | | | | |
| 5 | 1 | Validate a traffic level | `traffic_app.traffic.validate_level` | | | | | | |
| 6 | 1 | View traffic for one road | `traffic_app.traffic.get_road_traffic` | | | | | | |
| 16 | 2 | Update a road's traffic | `traffic_app.traffic.update_traffic` | | | | | | |
| 17 | 2 | Show a congestion summary | `traffic_app.traffic.congestion_summary` | | | | | | |
| 18 | 2 | Handle roads with no traffic update | `traffic_app.traffic.find_roads_without_traffic` | | | | | | |
| 28 | 3 | Add incident effects to congestion | `traffic_app.traffic.apply_incident_effects` | | | | | | |
| 29 | 3 | Rank the most congested roads | `traffic_app.traffic.rank_congested_roads` | | | | | | |
| 30 | 3 | Flag outdated traffic data | `traffic_app.traffic.flag_outdated_traffic` | | | | | | |

## Member C: Mohan Gullipalli (mg600)

| # | Sprint | Story | Function | Issue | Branch | Points | Start | End | Status |
|---|---|---|---|---|---|---|---|---|---|
| 7 | 1 | Report an incident | `traffic_app.incidents.report_incident` | | | | | | |
| 8 | 1 | Validate incident details | `traffic_app.incidents.validate_incident` | | | | | | |
| 9 | 1 | List all incidents | `traffic_app.incidents.list_incidents` | | | | | | |
| 19 | 2 | Resolve an incident | `traffic_app.incidents.resolve_incident` | | | | | | |
| 20 | 2 | List active incidents | `traffic_app.incidents.list_active_incidents` | | | | | | |
| 21 | 2 | Filter incidents by road or severity | `traffic_app.incidents.filter_incidents` | | | | | | |
| 31 | 3 | Calculate the route penalty caused by incidents | `traffic_app.incidents.route_penalty` | | | | | | |
| 32 | 3 | Calculate an incident's priority | `traffic_app.incidents.incident_priority` | | | | | | |
| 33 | 3 | Produce an incident summary | `traffic_app.incidents.incident_summary` | | | | | | |

## Member D: Shiva Prasad Naragoni (spn17)

| # | Sprint | Story | Function | Issue | Branch | Points | Start | End | Status |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 1 | Create the text menu | `traffic_app.menu.show_menu` | | | | | | |
| 11 | 1 | Connect menu options to features | `traffic_app.menu.run_choice` | | | | | | |
| 12 | 1 | Handle invalid menu input | `traffic_app.menu.read_choice` | | | | | | |
| 22 | 2 | Represent road connections for routing | `traffic_app.routes.build_road_map` | | | | | | |
| 23 | 2 | Find possible routes | `traffic_app.routes.find_routes` | | | | | | |
| 24 | 2 | Score a route using distance and traffic | `traffic_app.routes.score_route` | | | | | | |
| 34 | 3 | Suggest the best route | `traffic_app.routes.best_route` | | | | | | |
| 35 | 3 | Suggest an alternative route | `traffic_app.routes.alternative_route` | | | | | | |
| 36 | 3 | Explain why no route is available | `traffic_app.routes.explain_no_route` | | | | | | |

