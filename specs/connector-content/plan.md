# CONN-JENA-MCP-CONNECTOR-CONTENT — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

`pyproject.toml` declares `jena-mcp` as the connector identity. `create_mcp_server` resolves the packaged content of `jena_mcp` from it.

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk, fastmcp
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest; the proof level each row names
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A
- **Constraints**: one tool per API operation; shared capabilities come from the SDK
- **Scale/Scope**: 1 rows

## Constitution Check

- One owner per concept: pass. The connector owns one external system's calls, mappings and tools only.
- Connectors depend on the SDK and are called through arbora: pass.
- No ratchets: pass. The rows add no suppression.

## Project Structure

```text
pyproject.toml  existing
```

## Phase 0: Research

No unknowns. Each row names the code it touches.

## Phase 1: Design

The rows are delivered in place; the design is the caller chain below.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `ruff-format`, `connector-standard`, `secrets`, `tests-fast`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

1. `CONN-JENA-MCP-CONNECTOR-CONTENT-R001`: console_script jena-mcp (scion_sdk.cli:serve L18) -> installed_connectors -> jena_mcp/__init__.py::connector -> scion_sdk._connector_serve.build_server (L39), which serves the packaged skills, ontology (jena_mcp/ontology/jena.ttl) and prompts.
2. `CONN-JENA-MCP-CONNECTOR-CONTENT-R005`: MCP `prompts/list` -> `jena_mcp/prompts/jena-mcp-data-integration-analyst.json` served by the SDK from the package.
3. `CONN-JENA-MCP-CONNECTOR-CONTENT-R006`: MCP `prompts/list` -> `jena_mcp/prompts/jena-mcp-knowledge-engineer.json` served by the SDK from the package.
4. `CONN-JENA-MCP-CONNECTOR-CONTENT-R007`: MCP `prompts/list` -> `jena_mcp/prompts/jena-mcp-operator.json` served by the SDK from the package.
5. `CONN-JENA-MCP-CONNECTOR-CONTENT-R008`: MCP `prompts/list` -> `jena_mcp/prompts/jena-mcp-triplestore-administrator.json` served by the SDK from the package.

## Cross-repo seams

none. The cited owner rows are library capabilities the connector calls in process; spec.md names them.
