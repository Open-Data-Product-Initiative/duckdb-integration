---
name: odp-duckdb-inspect
description: Describe the ordered schema, row count and observed date range of one local Parquet file.
license: Apache-2.0
metadata:
  version: 0.1.0
  odps-display-name: Inspect a Parquet delivery
  odps-status: experimental
  odps-kind: skill
  odps-scope: sdk
  odps-source-type: external
  odps-release-history: RELEASE-HISTORY.md
  odps-domains: '[]'
  odps-license: '"Apache-2.0"'
  odps-owner: '"Open Data Product Initiative"'
  odps-creators: '[]'
  odps-maintainers: '[]'
  odps-sdk: '{"package":"open-data-products","version_scheme":"pep440","constraint":">=1.0.0.dev1","evidence":null}'
  odps-plugins: '[{"id":"odp-duckdb","store_plugin_id":"duckdb","required":true,"license_class":"open","installation_url":"https://github.com/Open-Data-Product-Initiative/duckdb-integration","details_url":"https://plugins.maysano.com/plugins/duckdb/"}]'
  odps-dependencies: '[]'
  odps-environments: '{"claude-code":{"evidence":null,"status":"untested","tested_versions":null},"codex":{"evidence":null,"status":"untested","tested_versions":null}}'
  odps-effects: '["read"]'
  odps-execution-paths: '["cli"]'
  odps-workflow-paths: '[]'
  odps-resources: '["assets/orders.parquet"]'
  odps-catalog-url: https://raw.githubusercontent.com/Maysano/Professional-skills-and-workflows/main/catalog/index.json
---

# Inspect a Parquet delivery

## Goal

Describe the ordered schema, row count and observed date range of one local Parquet file.

## Inputs

Single local Parquet file and exact top-level DATE or TIMESTAMP column. Use the bundled example from this skill directory.

## Checks for Claude and Codex

**NOTE — Required: keep this section and mandatory Claude and Codex guidance:** Keep this shared guidance unchanged in every skill and workflow. Add task-specific checks after this block.

Before starting, use your normal shell to check task inputs, the output location, and required SDK and plugins. If a required SDK or plugin is missing, explain its purpose and use the verified installation instructions in this skill with the user's authorization, then recheck it and resume the original task. If installation or compatibility is unknown, stop only the affected steps and report the blocker. Do not ask for or expose credentials.

For each required commercial plugin, check whether the user already has a valid license through the documented local check or existing account. If access is missing, explain which capability requires it and suggest checking with their organization’s license administrator. Never request license secrets. Optional plugins do not block unrelated tasks. For a declared Maysano plugin, match its `store_plugin_id` exactly in https://plugins.maysano.com/api/plugin-index. For setup or access information, use only the matching `codex_info_url` from the index. If the index, ID or information URL is unavailable, report that the information link is unavailable and continue any supported local work. Do not guess a link. A listing does not establish compatibility or entitlement.

If the user wants to buy a required commercial license, show the verified `details_url` for that exact plugin in the Maysano store. Let the user complete the purchase there. Never submit an order or request payment details.

### Task-specific checks

Use Python 3.12. Verify `open-data-products duckdb setup --json` returns `ok: true`. If the SDK or odp-duckdb is missing, install the tested pair into the project environment, then repeat setup.

```sh
python -m pip install "open-data-products @ git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" "odp-duckdb @ git+https://github.com/Open-Data-Product-Initiative/duckdb-integration.git@615f201e42fcf68aa8c3362d9d057fe6bf591c3f"
```

For setup diagnostics see [odp-duckdb-setup](https://github.com/Open-Data-Product-Initiative/duckdb-integration/tree/main/skills/odp-duckdb-setup).

## Steps

Run inspect and read schema, row_count and date_coverage. Report dated and undated rows separately. Timestamp-with-time-zone bounds use UTC calendar dates.

## Decisions and review

Null bounds can indicate empty or all-null input. Bounds alone cannot establish that every date in an interval is present. Exit 2 reports a file or column error on stderr.

## Output

Return ordered column names and logical types, row count, non-null and null counts and inclusive date bounds.

## Example

```sh
open-data-products duckdb inspect assets/orders.parquet --date-column order_date --json
```

The bundled file has four rows, three dated orders from 2025-01-02 to 2025-02-10 and one missing date.
