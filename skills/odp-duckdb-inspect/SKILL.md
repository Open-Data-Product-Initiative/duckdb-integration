---
name: odp-duckdb-inspect
description: Inspect one local Parquet delivery to report its column names and types, total row count, and observed date range for a selected date or timestamp column.
---

When the user supplies a Parquet file and date column, call the installed
DuckDB plugin with those inputs. Use the user's file path in their workspace.
For a request to run the example, run this command from the skill directory:

```sh
open-data-products duckdb inspect assets/orders.parquet --date-column order_date --json
```

Expect four rows. Three orders have a date, from 2025-01-02 through 2025-02-10,
and one has a missing date.

Report
the row count separately from the number of dated records. Both bounds are
null if the column has no observed dates. The bounds describe the earliest and
latest observations; dates in between may be absent. Timezone-aware timestamps
use UTC calendar dates. On exit code 2, read the error on stderr.
