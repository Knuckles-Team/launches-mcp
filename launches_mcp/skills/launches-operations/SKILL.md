---
name: launches-operations
skill_type: skill
domain: connector
description: >-
  Read the Launch Library 2 feed through the connector's MCP tools. Use when
  answering questions about upcoming launches, the latest launches, launch
  providers, nets, pads, statuses or mission context.
---

# Launches operations

1. Read the upcoming list with `launches_get_upcoming_launches` (soonest
   first) or the latest list with `launches_get_latest_launches` (most
   recent first); `limit` is a whole number in 1..100, the service's own
   page cap.
2. Report launches with their names, providers, nets and statuses. Never
   invent a launch, a time or an outcome the catalog does not report.
3. The catalog is a public document that disclaims complete accuracy:
   report records as reported; never present them as mission truth.
4. The feed models launch events — events, never people: no answer names a
   natural person as a subject of the data, and crew listings in the
   source's detailed documents are not part of this surface.
