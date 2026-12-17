# CONN-JENA-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.data.jena-mcp — jena-mcp

Owner: jena-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `jena-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `jena-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-JENA-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### Edge Cases

- If `CONN-JENA-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.

## Requirements

- **FR-001**: Default content. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: The packaged ontology extends only the core ontology and redeclares no core term (`CONN-JENA-MCP-CONNECTOR-CONTENT-R002`).
- **FR-003**: Data integration analyst agent: read RDF data for ingestion and reporting. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R005`.
- **FR-004**: Knowledge engineer agent: query and curate RDF graphs. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R006`.
- **FR-005**: Jena operator agent. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R007`.
- **FR-006**: Triplestore administrator agent: keep Fuseki healthy and its datasets provisioned, backed up and compacted. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R008`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: The prompt `jena-mcp-data-integration-analyst` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R005`.
- **SC-003**: The prompt `jena-mcp-knowledge-engineer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R006`.
- **SC-004**: The prompt `jena-mcp-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R007`.
- **SC-005**: The prompt `jena-mcp-triplestore-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-JENA-MCP-CONNECTOR-CONTENT-R008`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-JENA-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-JENA-MCP-CONNECTOR-CONTENT-R002` | plan.md Production caller chain | T-002 | tests/test_ontology_extends_core.py::test_pack_declares_no_core_term |
| FR-003 | `CONN-JENA-MCP-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-JENA-MCP-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-JENA-MCP-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-JENA-MCP-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
