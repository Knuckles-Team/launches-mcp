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

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LAUNCHES-MCP-R001` | CONN-LAUNCHES-MCP-R001 (a limit outside 1..100 raises before any request; the contract names it BAD_LIMIT) | n/a: the SDK client owns the HTTP dependency and its retries | n/a: the tool holds no shared state | n/a: one read returns the whole document or an error | CONN-LAUNCHES-MCP-R001 (the read is a GET and safe to repeat) | CONN-LAUNCHES-MCP-R001 (the limit is capped at 100; the connector sets no timeout of its own) | n/a: the feed is a public document read with no credential | n/a: the tool holds no stored data |
| `CONN-LAUNCHES-MCP-R002` | CONN-LAUNCHES-MCP-R001 (the source tool refuses a bad limit) | CONN-LAUNCHES-MCP-R001 (the source reads through the feed tool) | n/a: the SDK source lifecycle owns sweeps | n/a: the SDK source lifecycle owns receipts and checkpoints | n/a: the SDK source lifecycle owns replay | n/a: the SDK source lifecycle bounds each sweep | n/a: the source reads a public feed | n/a: the declaration is static data and the engine owns retention |
| `CONN-LAUNCHES-MCP-R003` | n/a: the ontology file takes no input | CONN-LAUNCHES-MCP-R002 (the domain class comes from the source hint) | n/a: the ontology file is static | n/a: the ontology file loads whole | n/a: the ontology file is static | n/a: no I/O beyond a file read | n/a: the ontology holds no credential or data | CONN-LAUNCHES-MCP-R003 (a domain class in this file fails the test) |
| `CONN-LAUNCHES-MCP-R004` | CONN-LAUNCHES-MCP-R004 (a person class in a declaration fails the test) | n/a: the check reads local declarations | n/a: the check is static | n/a: the check reads local declarations | n/a: the check is a pure read | n/a: no I/O beyond file reads | CONN-LAUNCHES-MCP-R004 (no person subject exists to authorize) | CONN-LAUNCHES-MCP-R002 (a changed mapping reruns the same check) |
| `CONN-LAUNCHES-MCP-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-LAUNCHES-MCP-R005` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
| `CONN-LAUNCHES-MCP-R006` | n/a: the merge change validates the astrolabe-connector build before any surface moves | n/a: the merge input is the consolidation decision and both connectors' committed surfaces; a missing source refuses the merge before any surface changes | n/a: the merge is a single build-time cutover; no runtime state | `CONN-LAUNCHES-MCP-R006` (a partially moved surface is never served; the cutover is all-or-nothing and the suite must stay green) | `CONN-LAUNCHES-MCP-R006` (the cutover is deterministic: same inputs, same moved surface) | n/a: no runtime limit; the merge budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth moves with the tools | `CONN-LAUNCHES-MCP-R006` (a superseding consolidation decision re-points the merge and re-proves the row) |

## Row test entries

- `CONN-LAUNCHES-MCP-R005`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-LAUNCHES-MCP-R006`: `tests/test_merge_retirement.py::test_connector_is_retired_with_pointers` (planned; the merge change adds the test): after the merge change, every row of this connector is RETIRED with a pointer to an astrolabe-connector row, and no consumer references the retired surface.
