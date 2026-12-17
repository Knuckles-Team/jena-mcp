"""What Apache Jena provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration(
    title="Apache Jena",
    capabilities=(
        CapabilityClaim(id="graph", tool="jena_query"),
    ),
    dashboard=DashboardCard(widget_type="jena", name="Apache Jena", category="Data & Research", icon="database", env_prefix="JENA"),
)
