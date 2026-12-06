# CONN-LAUNCHES-MCP — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-LAUNCHES-MCP-R001` | `tests/test_api_client.py::test_the_upcoming_read_calls_the_list_endpoint` |
| T-002 | `CONN-LAUNCHES-MCP-R001` | `tests/test_api_client.py::test_the_latest_read_calls_the_previous_endpoint` |
| T-003 | `CONN-LAUNCHES-MCP-R001` | `tests/test_api_client.py::test_a_bad_limit_refuses` |
| T-004 | `CONN-LAUNCHES-MCP-R002` | `tests/test_api_client.py::test_the_declared_source_maps_onto_the_geospatial_launch_class` |
| T-005 | `CONN-LAUNCHES-MCP-R003` | `tests/test_api_client.py::test_the_ontology_declares_only_sync_bookkeeping` |
| T-006 | `CONN-LAUNCHES-MCP-R004` | `tests/test_api_client.py::test_the_connector_never_tracks_a_person` |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.
