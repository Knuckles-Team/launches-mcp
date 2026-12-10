# CONN-LAUNCHES-MCP quickstart

Run the served proof from a fresh checkout after `uv sync --locked --extra test`:

- `uv run pytest tests/test_api_client.py::test_the_upcoming_read_calls_the_list_endpoint -q`
- `uv run pytest tests/test_api_client.py::test_a_bad_limit_refuses -q`
- `uv run pytest tests/test_api_client.py -q`

The served scenario reads one launch list through `Api.get_upcoming_launches`. The ingest scenario loads the declared source and checks its mapping onto `SpaceLaunchEvent`.
