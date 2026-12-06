"""Declared data sources: typed data the SDK reads with `load_declaration`.

The launch stream maps onto the medulla geospatial-v1 vocabulary: each launch
becomes one :SpaceLaunchEvent (MEDULLA-GEOSPATIAL-R001; the mapping
contract's rule 4 "events happened at places") through the `ontology_class`
hint, never by re-declaring the class here. The mapping declares no fields:
the `net` the source states materializes as `occurredAt` at certification
time, and the source's edge is never a declared field. The Space Devs' terms
(data may be used and shared in any form; avoid forwarding it without added
value; attribution is encouraged, not mandatory) ride the evidence spine per
the mapping contract's rule 5. Bounded reads and durable receipts are the SDK
source lifecycle (SCION-SOURCE-INGEST-R001). See CONN-LAUNCHES-MCP-R002 and
the binding contracts: medulla
specs/geospatial-world-model/contracts/connector-geospatial-mapping.md and
scion-sdk specs/scion-source-ingest/contracts/geospatial-live-feed.md.
"""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="launches_get_upcoming_launches",
        source_id="launches_ll2_upcoming",
        record_type="SpaceLaunchEvent",
        records_path="results",
        id_field="id",
        title_field="name",
        ontology_class="SpaceLaunchEvent",
        fields={},
    ),
)
