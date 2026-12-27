# Can dispatch publish the February 10 depot scan report?

A parcel carrier supplies a retailer with a daily depot-scan data product. Dispatch uses it to report how many parcels reached each depot that day. The carrier’s dispatch notice for February 10, 2025 declares four scans. Before counting them, the retailer checks that each scan can be assigned to the declared day.

## What the provider sends

The provider sends [first-delivery.parquet](first-delivery.parquet) and a dispatch notice. For this example the agreed schema is `scan_id VARCHAR`, `depot_code VARCHAR`, `scan_date DATE`, in that order. The notice requires four rows, zero missing scan dates, and every observed date equal to `2025-02-10`. The provider later sends [corrected-delivery.parquet](corrected-delivery.parquet) for the same reporting day.

## Run it as the customer

From a checkout of the integration repository, follow the [installation instructions](../../README.md#install-and-verify) in an activated Python 3.12 virtual environment. From the repository root, copy the installed workflow into your project skills directory. For Claude Code use `.claude/skills` in both commands.

```sh
mkdir -p .agents/skills
cp -R "$VIRTUAL_ENV/share/open-data-products/odp-duckdb/skills/odp-duckdb-inspect" .agents/skills/
```

Open the repository in your agent from that environment and ask:

> Use $odp-duckdb-inspect on examples/customer-delivery/first-delivery.parquet with scan_date. Show the schema, row count, missing dates, and earliest and latest dates. We expect four scans, all dated 2025-02-10. Can dispatch use this file for the daily report? Repeat the check on corrected-delivery.parquet in the same directory.

To reproduce the two checks in a terminal, start from the repository root:

```sh
cd examples/customer-delivery
open-data-products duckdb inspect first-delivery.parquet --date-column scan_date --json
open-data-products duckdb inspect corrected-delivery.parquet --date-column scan_date --json
```

## The customer’s decision

**Hold the first file.** Its schema and row count match. Only three rows have dates. The earliest is February 9 and the latest is February 10. Including the file would mix reporting days and leave one scan unassigned. The customer keeps the current report in place and requests a corrected delivery.

**Use the corrected file.** The schema still matches, the file still has four rows, and all four now have dates. The minimum and maximum are both February 10. Dispatch can release this batch to the daily report under the agreed intake checks. Both inspections exit `0` because DuckDB successfully read both files. The customer applies the acceptance rule to the returned values.
