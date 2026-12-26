# DuckDB integration for the Open Data Products SDK

This free SDK extension inspects one local Parquet file and reports its ordered column names and DuckDB
logical types, total row count, and observed date coverage for a selected column.

## Install and verify

From a checkout of this repository in a Python 3.12 environment, install the SDK
revision with extension CLI roots and the integration together.

```sh
python -m pip install "git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@5472a3d6d31e83344d84a3bfa200395173f95754" .
open-data-products duckdb setup --json
```

Skills are installed under `share/open-data-products/odp-duckdb/skills/` in the
Python environment. Select the skill directory in your agent host.

## Inspect a delivery

From this checkout, run the example included in the inspection skill:

```sh
open-data-products duckdb inspect skills/odp-duckdb-inspect/assets/orders.parquet --date-column order_date --json
```

The example has four rows and three columns: `order_id` (INTEGER),
`order_date` (DATE), and `amount` (DECIMAL(10,2)). Three rows have order dates,
ranging from 2025-01-02 through 2025-02-10. One order has a null date.

Use the exact name of a top-level DATE or TIMESTAMP column. The bounds are
inclusive calendar dates. Timezone-aware timestamps use UTC. The total row
count includes rows with missing dates. Empty files with a Parquet schema and
all-null date columns return null bounds. Exit code 0 indicates a completed
inspection. A file or column error returns exit code 2 and a JSON error on stderr.

The same operation is available to Python callers:

```python
from odp_duckdb import inspect_parquet

report = inspect_parquet("orders.parquet", date_column="order_date")
print(report["row_count"], report["date_coverage"])
```

## Development

Install `pytest` and run `python -m pytest -q` after installing the package.
This repository follows the Maysano reference plugin descriptor, command and
skill packaging conventions. To check a standard installed wheel with the
reference tooling, run `reference-plugin conformance --distribution odp-duckdb --json`.
For the optional native build, run the reference checkout's
`tools/build_plugins.py` with this repository as a source argument and
`ODPI_REFERENCE_BUILD=1`. Standard source and wheel installs use public build tooling.

License: Apache-2.0.
