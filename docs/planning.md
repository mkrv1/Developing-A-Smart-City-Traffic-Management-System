# User stories

Fill in story points from the team's real Planning Poker votes, and dates as the work happens.

| # | Sprint | Owner | Story | Function | Points | Start | End |
|---|---|---|---|---|---|---|---|
| 1 | 1 | A | Add a road | `traffic_app.roads.add_road` | | | |
| 2 | 1 | A | List all roads | `traffic_app.roads.list_roads` | | | |
| 3 | 1 | A | Find a road by ID | `traffic_app.roads.find_road` | | | |
| 4 | 1 | B | Record a traffic update | `traffic_app.traffic.record_traffic` | | | |
| 5 | 1 | B | Validate a traffic level | `traffic_app.traffic.validate_level` | | | |
| 6 | 1 | B | View traffic for one road | `traffic_app.traffic.get_road_traffic` | | | |
| 7 | 1 | C | Report an incident | `traffic_app.incidents.report_incident` | | | |
| 8 | 1 | C | Validate incident details | `traffic_app.incidents.validate_incident` | | | |
| 9 | 1 | C | List all incidents | `traffic_app.incidents.list_incidents` | | | |
| 10 | 1 | D | Create the text menu | `traffic_app.menu.show_menu` | | | |
| 11 | 1 | D | Connect menu options to features | `traffic_app.menu.run_choice` | | | |
| 12 | 1 | D | Handle invalid menu input | `traffic_app.menu.read_choice` | | | |
| 13 | 2 | A | Add an intersection | `traffic_app.roads.add_intersection` | | | |
| 14 | 2 | A | Connect a road to two intersections | `traffic_app.roads.connect_road` | | | |
| 15 | 2 | A | Reject duplicate or invalid road data | `traffic_app.roads.validate_road` | | | |
| 16 | 2 | B | Update a road's traffic | `traffic_app.traffic.update_traffic` | | | |
| 17 | 2 | B | Show a congestion summary | `traffic_app.traffic.congestion_summary` | | | |
| 18 | 2 | B | Handle roads with no traffic update | `traffic_app.traffic.find_roads_without_traffic` | | | |
| 19 | 2 | C | Resolve an incident | `traffic_app.incidents.resolve_incident` | | | |
| 20 | 2 | C | List active incidents | `traffic_app.incidents.list_active_incidents` | | | |
| 21 | 2 | C | Filter incidents by road or severity | `traffic_app.incidents.filter_incidents` | | | |
| 22 | 2 | D | Represent road connections for routing | `traffic_app.routes.build_road_map` | | | |
| 23 | 2 | D | Find possible routes | `traffic_app.routes.find_routes` | | | |
| 24 | 2 | D | Score a route using distance and traffic | `traffic_app.routes.score_route` | | | |
| 25 | 3 | A | Update a road's details | `traffic_app.roads.update_road` | | | |
| 26 | 3 | A | Delete a road only if it is unused | `traffic_app.roads.delete_road` | | | |
| 27 | 3 | A | Filter roads by intersection or distance | `traffic_app.roads.filter_roads` | | | |
| 28 | 3 | B | Add incident effects to congestion | `traffic_app.traffic.apply_incident_effects` | | | |
| 29 | 3 | B | Rank the most congested roads | `traffic_app.traffic.rank_congested_roads` | | | |
| 30 | 3 | B | Flag outdated traffic data | `traffic_app.traffic.flag_outdated_traffic` | | | |
| 31 | 3 | C | Calculate the route penalty caused by incidents | `traffic_app.incidents.route_penalty` | | | |
| 32 | 3 | C | Calculate an incident's priority | `traffic_app.incidents.incident_priority` | | | |
| 33 | 3 | C | Produce an incident summary | `traffic_app.incidents.incident_summary` | | | |
| 34 | 3 | D | Suggest the best route | `traffic_app.routes.best_route` | | | |
| 35 | 3 | D | Suggest an alternative route | `traffic_app.routes.alternative_route` | | | |
| 36 | 3 | D | Explain why no route is available | `traffic_app.routes.explain_no_route` | | | |
