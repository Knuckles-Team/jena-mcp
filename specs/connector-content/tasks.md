# CONN-JENA-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R002 The pack extends only the core ontology.
- [x] T003 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R003 Run on the scion-sdk the connector declares: bind the installed-version test.
- [ ] T004 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R004 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T005 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R005 Data integration analyst agent: read RDF data for ingestion and reporting.
- [ ] T006 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R006 Knowledge engineer agent: query and curate RDF graphs.
- [ ] T007 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R007 Jena operator agent.
- [ ] T008 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R008 Triplestore administrator agent: keep Fuseki healthy and its datasets provisioned, backed up and compacted.
- [ ] T009 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R009 The connector declares what it provides to the core.
- [ ] T010 [US1] CONN-JENA-MCP-CONNECTOR-CONTENT-R010 Every hand-written tool states its effect: read, write or destructive.
