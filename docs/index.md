# Apache Jena

Connects to an Apache Jena Fuseki server so you can run SPARQL queries, list datasets, post graphs, and start backups or compaction.

**Ask your agent**

- Which datasets are loaded on this Jena server?
- Which people were born after 1990 in the dataset?
- How many triples does the current graph hold?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Apache Jena tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install jena-mcp
```

**What needs your approval.** Anything that changes data asks first, for example `jena_backup`, `jena_compact`, `jena_create_dataset`, `jena_delete_dataset`.

## Overview

`jena-mcp` wraps an Apache Jena **Fuseki** server's REST surface — the SPARQL
Protocol, the Graph Store Protocol (GSP), and the Fuseki administration API — with

- **`JenaApi`** — a tolerant `requests`-based REST facade over a Fuseki endpoint,
  organized by protocol (SPARQL, Graph Store, administration); every call degrades
  to a clear error rather than failing silently.
- **One typed MCP tool per operation** — `jena_query`, `jena_update`, the
  `jena_*_graph` tools and the admin tools — covering reads, writes, and server administration.
  the same tool surface.

The server **remains inactive when credentials are absent**, so it is safe to
register before a Fuseki endpoint is reachable.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `JenaApi` client, and the CLI.
- :material-database-cog: **[Backing Platform](platform.md)** — deploy Apache Jena Fuseki with Docker.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:JENA-*` registry.

</div>

## Quick start

```bash
pip install "jena-mcp[mcp]"
jena-mcp                          # stdio MCP server (default transport)
```

Connect it to a Fuseki server:

```bash
export JENA_FUSEKI_URL=http://your-fuseki:3030
export JENA_USERNAME=admin
export JENA_PASSWORD=admin
jena-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
full matrix (PyPI extras, Docker image, all transports, reverse proxy, DNS).
