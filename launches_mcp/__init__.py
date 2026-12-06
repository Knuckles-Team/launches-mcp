"""MCP connector for the Launch Library 2 launch-event feed."""

from scion_sdk.connector import Connector

from .api_client import Api
from .auth import get_client

connector = Connector(
    api=Api,
    get_client=get_client,
    instructions=(
        "Operate the Launch Library 2 feed. Read the upcoming and latest "
        "launch lists; report each launch as the catalog reports it, with "
        "the net the source states. The catalog is a public document: it "
        "disclaims complete accuracy, and launches are events, never people."
    ),
)
