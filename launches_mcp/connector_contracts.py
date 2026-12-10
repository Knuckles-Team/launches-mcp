"""What the launches surface declares: tool use, links, data locations and roles.

The SDK serves these as the `ontology://` contracts resource and answers "how
do I do task X" from them. Every tool is called by a step and named by a link.
The location holds the medulla geospatial-v1 class the stream maps onto
(:SpaceLaunchEvent, MEDULLA-GEOSPATIAL-R001; the mapping contract's rule 4
"events happened at places"); the connector's own ontology declares only its
sync-lifecycle bookkeeping (CONN-LAUNCHES-MCP-R003).
"""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    Refusal,
    SurfaceLink,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        "read-upcoming-launches",
        (
            ToolStep(
                "launches_get_upcoming_launches",
                params=("limit",),
                result=("count", "results"),
                refusals=(
                    Refusal(
                        "BAD_LIMIT",
                        "limit must be a whole number in 1..100",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "read-latest-launches",
        (
            ToolStep(
                "launches_get_latest_launches",
                params=("limit",),
                result=("count", "results"),
                refusals=(
                    Refusal(
                        "BAD_LIMIT",
                        "limit must be a whole number in 1..100",
                    ),
                ),
            ),
        ),
    ),
)
LINKS = (
    SurfaceLink(
        "read-upcoming-launches",
        tools=("launches_get_upcoming_launches",),
        prompts=("launches-operator", "launches-steward"),
        skills=("launches-operations",),
    ),
    SurfaceLink(
        "read-latest-launches",
        tools=("launches_get_latest_launches",),
        prompts=("launches-operator", "launches-steward"),
        skills=("launches-operations",),
    ),
)
LOCATIONS = (
    DataLocation(
        "launches_ll2_upcoming",
        ("SpaceLaunchEvent",),
        "LAUNCHES_BASE_URL",
        "launches_get_upcoming_launches",
        federation_key="id",
    ),
)
ROLES = (
    BusinessRole("steward", tasks=("read-upcoming-launches", "read-latest-launches")),
)
