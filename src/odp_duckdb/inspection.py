"""Inspect one local Parquet distribution with DuckDB."""

from glob import escape
from pathlib import Path

import duckdb


def inspect_parquet(path: str | Path, *, date_column: str) -> dict:
    """Return the ordered DuckDB schema, row count and observed calendar dates."""
    file = Path(path)
    if not file.is_file():
        raise ValueError("Expected one existing local Parquet file")

    with duckdb.connect() as connection:
        # DuckDB treats paths as glob patterns even when a literal file exists.
        rows = connection.read_parquet(
            escape(file.resolve().as_posix()), hive_partitioning=False
        )
        schema = dict(zip(rows.columns, map(str, rows.types), strict=True))
        if date_column not in schema:
            raise ValueError(f"Unknown date column: {date_column}")
        column_type = schema[date_column]
        if column_type not in {
            "DATE",
            "TIMESTAMP",
            "TIMESTAMP_S",
            "TIMESTAMP_MS",
            "TIMESTAMP_NS",
            "TIMESTAMP WITH TIME ZONE",
        }:
            raise ValueError(
                f"Column {date_column!r} must be DATE or TIMESTAMP, got {column_type}"
            )
        if column_type == "TIMESTAMP WITH TIME ZONE":
            connection.execute("SET TimeZone = 'UTC'")

        column = '"' + date_column.replace('"', '""') + '"'
        count, present, earliest, latest = rows.aggregate(
            f"count(*), count({column}), "
            f"cast(min({column}) as date)::varchar, cast(max({column}) as date)::varchar"
        ).fetchone()

    return {
        "schema": [{"name": name, "type": dtype} for name, dtype in schema.items()],
        "row_count": count,
        "date_coverage": {
            "column": date_column,
            "min_date": earliest,
            "max_date": latest,
            "non_null_count": present,
            "null_count": count - present,
        },
    }
