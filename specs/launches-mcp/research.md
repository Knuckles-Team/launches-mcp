# CONN-LAUNCHES-MCP — Research

## Grounding

- Entry point: `launches_mcp/api_client.py:46` serves `Api.get_upcoming_launches` as a tool.
- Entry point: `launches_mcp/api_client.py:54` serves `Api.get_latest_launches` as a tool.
- Caller: `launches_mcp/api_client.py:62` runs the shared read for both tools.
- Contract: `launches_mcp/api_client.py:32` holds the limit guard, capped at `launches_mcp/api_client.py:27`.
- Contract: `launches_mcp/connector_contracts.py:30` declares the BAD_LIMIT refusal for the upcoming tool.
- Contract: `launches_mcp/connector_contracts.py:46` declares the BAD_LIMIT refusal for the latest tool.
- Contract: `launches_mcp/connector_contracts.py:68` declares the data location for the launch stream.
- Data store: `launches_mcp/connector_sources.py:43` declares the one source, `launches_ll2_upcoming`.
- Data store: none held by the connector; `launches_mcp/connector_sources.py:43` hands records to the engine.
- Caller: `launches_mcp/auth.py:11` builds the SDK-governed HTTP client with no outbound auth.
- Caller: `launches_mcp/auth.py:19` returns the client to the SDK.
- Existing row: `CONN-LAUNCHES-MCP-R001` covers the two read tools.
- Existing row: `CONN-LAUNCHES-MCP-R002` covers the source mapping.
- Existing row: `CONN-LAUNCHES-MCP-R003` covers the bookkeeping ontology.
- Existing row: `CONN-LAUNCHES-MCP-R004` covers the ethics boundary.
- Cross-repo row: `MEDULLA-GEOSPATIAL-R001` owns the SpaceLaunchEvent vocabulary.
- Cross-repo row: `MEDULLA-GEOSPATIAL-R002` owns the geospatial shapes.
- Cross-repo row: `SCION-SOURCE-INGEST-R001` owns bounded reads and durable receipts.
- Cross-repo row: `SCION-SOURCE-INGEST-R018` owns the geospatial live-feed convention.
- Test: `tests/test_api_client.py:38` binds the upcoming read, and `tests/test_api_client.py:72` binds the limit guard.

## Assumptions

- A-1: The limit guard raises plain errors and the contract names them BAD_LIMIT. Status: resolved-by-fact `launches_mcp/api_client.py:35`. Decision: the spec says the code raises, and the contract names the refusal BAD_LIMIT.
- A-2: The anonymous tier needs no token. Status: resolved-by-fact `launches_mcp/auth.py:11`. Decision: the client uses NoAuth and holds no secret.
- A-3: The SDK pages and bounds the ingest read. Status: decided D-1. Decision: the connector adds no paging or retention code and relies on SCION-SOURCE-INGEST-R001.
- A-4: The list result shape is count plus results. Status: resolved-by-fact `launches_mcp/api_client.py:65`. Decision: the tool returns those two keys only.

## Gap sweep

- crud: CONN-LAUNCHES-MCP-R001
- consumers: CONN-LAUNCHES-MCP-R002
- config: n/a: the one setting, the base URL, is read by the SDK client factory and adds no behavior
- docs: CONN-LAUNCHES-MCP-R004
- observability: n/a: the SDK serves trace events and metrics, and the connector emits none
- security-privacy: CONN-LAUNCHES-MCP-R004
- performance: CONN-LAUNCHES-MCP-R001
- deploy: n/a: the SDK renders the container and the connector ships as a package
- non-goals: n/a: the Scope section of spec.md lists the out-of-scope items

## Contradictions

- same-repo: none found against the rows of this repository
- cross-repo-index: none found; the index is absent locally, so the cited rows are checked by name only
- constitution: none found
- ecosystem-boundaries: none found; the connector depends on scion-sdk only and reaches medulla through the source hint

## Alternatives

- One dispatch tool with a path argument. Rejected: the feed has two list operations and the fleet serves one tool per operation.
- Declare crew and payload fields on the source. Rejected: a crew field names a natural person, and payload records are follow-on rows.
- Redeclare SpaceLaunchEvent in the connector ontology. Rejected: medulla owns the class and a copy would drift.
- Silently cut a limit above 100. Rejected: the service page cap makes a refusal clearer than a short result.

## Decisions

- D-1: The SDK pages and bounds the ingest read, and the connector adds no paging or retention code.
- D-2: Licence checks for a use class stay in the engine, and the connector holds no refusal for them.
- D-3: The connector keeps the contract code as a declared name and raises plain exceptions, because the SDK offers no code mapping. (Superseded by CONN-LAUNCHES-MCP-R005: SDK 0.16 ships `RefusalError`, so the declared refusal now rides the typed-refusal exception and carries its code.)
- D-4: The cross-repo index check waits for the index, and the note states the rows are checked by name only.

## SDK refusal mapping

Fact: the SDK invokes an `Api` method with no exception handler (`scion_sdk/mcp/_method_invoke.py:98-137`). The served middleware stack puts `TypedRefusalErrorHandlingMiddleware` first (`scion_sdk/mcp/middleware.py:125-128`). That class passes through only an exception with an integer `code` and a string `reason`, or a `PermissionError` (`scion_sdk/mcp/middleware.py:59-78`). A plain ValueError or TypeError falls to the stock handler, which returns the MCP error `-32602 Invalid params: <message>` (`fastmcp/server/middleware/error_handling.py:105-106`). The SDK reads `Refusal(code=...)` entries only to render the contract graph and to count declared refusals (`scion_sdk/surface_contracts/__init__.py:335-341`, `:565-570`). It maps no code onto a raised exception. The caller sees the message text and the invalid-params code, and never the contract code.

## Review

- Author: connector author agent
- Reviewer: independent reviewer agent
- R-1: The contract declares BAD_LIMIT, yet the code raises a plain ValueError or TypeError and the SDK never maps the code. Closed by: decided D-3.
- R-2: R002 said a deployment whose use class the terms refuse refuses the stream, and no code or test does that. Closed by: CONN-LAUNCHES-MCP-R002.
- R-3: Two citations of the source declaration pointed at the module docstring and not at `SOURCES`. Closed by: CONN-LAUNCHES-MCP-R002.
- R-4: The plan named a default base URL and an SDK geospatial module that no code in the repository or installed SDK shows. Closed by: CONN-LAUNCHES-MCP-R001.
- R-5: The cross-repo index note named a gate run that the review could not reproduce. Closed by: decided D-4.
