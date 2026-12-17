"""What Apache Jena provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Query and manage an Apache Jena Fuseki server: run SPARQL, read and write RDF graphs, "
        "and administer datasets, backups and tasks."
    ),
    asks=(
        "Which datasets does my Fuseki server hold, and are they online?",
        "Run a SPARQL query that counts the triples per class in the research dataset.",
        "Back up the research dataset and tell me when the backup task has finished.",
    ),
    example=ProfileExample(
        tool="jena_list_datasets",
        arguments={},
        text="Lists the datasets on the server and their state; nothing on the server changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="SPARQL",
            can_do="Run SPARQL read queries and SPARQL updates against a dataset.",
            tools=("jena_query", "jena_update"),
        ),
        ProfilePurpose(
            purpose="Graphs",
            can_do="Fetch, merge into, replace or drop an RDF graph.",
            tools=("jena_get_graph", "jena_post_graph", "jena_put_graph", "jena_delete_graph"),
        ),
        ProfilePurpose(
            purpose="Datasets",
            can_do="List, inspect, create and delete datasets, and set one online or offline.",
            tools=(
                "jena_list_datasets",
                "jena_dataset_info",
                "jena_create_dataset",
                "jena_delete_dataset",
                "jena_set_dataset_state",
            ),
        ),
        ProfilePurpose(
            purpose="Backup and compaction",
            can_do="Start a backup or a compaction of a dataset and follow the background task.",
            tools=("jena_backup", "jena_compact", "jena_list_tasks", "jena_task_info"),
        ),
        ProfilePurpose(
            purpose="Server health",
            can_do="Check that the server is alive and read its build info, statistics and metrics.",
            tools=("jena_ping", "jena_server_info", "jena_stats", "jena_metrics"),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Read normalised SPARQL results for loading into the knowledge graph.",
            tools=("jena_source_records",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="APACHE_JENA_URL",
            required=True,
            meaning="Base URL of the Fuseki server (JENA_URL is accepted as a fallback).",
            example="http://localhost:3030",
        ),
        ProfileSetting(
            name="APACHE_JENA_TOKEN",
            required=False,
            meaning="Bearer token for a protected server (JENA_TOKEN is accepted as a fallback).",
            example="<your-token>",
        ),
        ProfileSetting(
            name="JENA_USERNAME",
            required=False,
            meaning="User name for basic authentication.",
            example="admin",
        ),
        ProfileSetting(
            name="JENA_PASSWORD",
            required=False,
            meaning="Password for basic authentication.",
            example="<your-password>",
        ),
        ProfileSetting(
            name="JENA_DATASET",
            required=False,
            meaning="Dataset used when a call does not name one.",
            example="research",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="Apache Jena",
    profile=PROFILE,
    capabilities=(
        CapabilityClaim(id="graph", tool="jena_query"),
    ),
    dashboard=DashboardCard(widget_type="jena", name="Apache Jena", category="Data & Research", icon="database", env_prefix="JENA"),
)
