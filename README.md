# Apache Jena

[Pages](https://knuckles-team.github.io/jena-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=jena-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/jena-mcp)](https://pypi.org/project/jena-mcp/) [![License](https://img.shields.io/pypi/l/jena-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/jena-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/jena-mcp/actions/workflows/connector.yml)

Query and manage an Apache Jena Fuseki server: run SPARQL, read and write RDF graphs, and administer datasets, backups and tasks.

## What you can ask

- Which datasets does my Fuseki server hold, and are they online?
- Run a SPARQL query that counts the triples per class in the research dataset.
- Back up the research dataset and tell me when the backup task has finished.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Apache Jena tools")`. Arbora serves this connector as the fleet server `jena-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `jena-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install jena-mcp
APACHE_JENA_URL=http://localhost:3030 jena-mcp --transport stdio
```

## Example

Lists the datasets on the server and their state; nothing on the server changes.

```python
act(
    op="fleet.call",
    params={
        "server": "jena-mcp",
        "tool": "jena_list_datasets",
        "arguments": {},
    },
)
```

## Tools by purpose

20 tools; 10 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| SPARQL | Run SPARQL read queries and SPARQL updates against a dataset. | `jena_query`, `jena_update` |
| Graphs | Fetch, merge into, replace or drop an RDF graph. | `jena_delete_graph`, `jena_post_graph`, `jena_put_graph` |
| Datasets | List, inspect, create and delete datasets, and set one online or offline. | `jena_create_dataset`, `jena_delete_dataset`, `jena_set_dataset_state` |
| Backup and compaction | Start a backup or a compaction of a dataset and follow the background task. | `jena_backup`, `jena_compact` |
| Server health | Check that the server is alive and read its build info, statistics and metrics. | none |
| Knowledge graph | Read normalised SPARQL results for loading into the knowledge graph. | none |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `APACHE_JENA_URL` | yes | Base URL of the Fuseki server (JENA_URL is accepted as a fallback). |
| `APACHE_JENA_TOKEN` | no | Bearer token for a protected server (JENA_TOKEN is accepted as a fallback). |
| `JENA_USERNAME` | no | User name for basic authentication. |
| `JENA_PASSWORD` | no | Password for basic authentication. |
| `JENA_DATASET` | no | Dataset used when a call does not name one. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
