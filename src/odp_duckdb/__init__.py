"""ODPI DuckDB integration."""

PLUGIN_DESCRIPTOR = "plugin.json"

from .inspection import inspect_parquet

__all__ = ["PLUGIN_DESCRIPTOR", "inspect_parquet"]
