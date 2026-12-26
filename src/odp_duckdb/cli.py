"""Command-line interface for the DuckDB integration."""

import argparse
from importlib.metadata import version
import json
import sys

import duckdb

from open_data_products import discover_plugins

from .inspection import inspect_parquet

PLUGIN_ID = "odp-duckdb"


def setup_report():
    """Check whether the SDK recognizes the installed plugin descriptor."""
    plugin = next((item for item in discover_plugins() if item["id"] == PLUGIN_ID), {})
    return {
        "plugin": PLUGIN_ID,
        "ok": plugin.get("status") == "declared",
        "sdk_version": version("open-data-products"),
        "capabilities": [item["id"] for item in plugin.get("capabilities", [])],
    }


def main(argv=None, *, prog=PLUGIN_ID):
    parser = argparse.ArgumentParser(prog=prog)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("setup", help="Check installed SDK discovery")
    setup.add_argument("--json", action="store_true", help="Emit JSON (default)")
    inspect = commands.add_parser("inspect", help="Inspect a local Parquet file")
    inspect.add_argument("file", help="Path to a single local Parquet file")
    inspect.add_argument(
        "--date-column", required=True, help="Exact date or timestamp column name"
    )
    inspect.add_argument("--json", action="store_true", help="Emit JSON (default)")
    args = parser.parse_args(argv)
    if args.command == "inspect":
        try:
            report = inspect_parquet(args.file, date_column=args.date_column)
        except (OSError, ValueError, duckdb.Error) as error:
            print(json.dumps({"error": str(error)}), file=sys.stderr)
            return 2
        print(json.dumps(report, indent=2))
        return 0
    report = setup_report()
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 2
