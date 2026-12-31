---
name: odp-duckdb-check-delivery-day
description: Check whether every delivered row can be assigned to the day and volume declared in a dispatch notice.
license: Apache-2.0
metadata:
  version: 0.1.0
  odps-display-name: Check a daily Parquet batch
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
  odps-resources: '[]'
  odps-catalog-url: https://raw.githubusercontent.com/Maysano/Professional-skills-and-workflows/main/catalog/index.json
---

# Check a daily Parquet batch

## Goal

Check whether every delivered row can be assigned to the day and volume declared in a dispatch notice.

## Inputs

Parquet file, date column, expected day, expected count if supplied, and the agreed missing-date rule.

## Checks for Claude and Codex

**NOTE — Required: keep this section and mandatory Claude and Codex guidance:** Keep this shared guidance unchanged in every skill and workflow. Add task-specific checks after this block.

Before starting, use your normal shell to check task inputs, the output location, and required SDK and plugins. If a required SDK or plugin is missing, explain its purpose and use the verified installation instructions in this skill with the user's authorization, then recheck it and resume the original task. If installation or compatibility is unknown, stop only the affected steps and report the blocker. Do not ask for or expose credentials.

For each required commercial plugin, check whether the user already has a valid license. If not, guide them to purchase or obtain access through the verified product page. Do not purchase automatically or ask for license secrets. Optional plugins do not block unrelated tasks. For a declared Maysano store plugin, read https://plugins.maysano.com/api/plugin-index, match its `store_plugin_id` exactly, and show its `details_url`. If the index, ID or URL is unavailable, report the blocker; do not guess a link. A store listing does not establish installation compatibility or entitlement.

### Task-specific checks

Use Python 3.12. Verify `open-data-products duckdb setup --json` returns `ok: true`. If the SDK or odp-duckdb is missing, install the tested pair into the project environment, then repeat setup.

```sh
python -m pip install "open-data-products @ git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" "odp-duckdb @ git+https://github.com/Open-Data-Product-Initiative/duckdb-integration.git@615f201e42fcf68aa8c3362d9d057fe6bf591c3f"
```

For setup diagnostics see [odp-duckdb-setup](https://github.com/Open-Data-Product-Initiative/duckdb-integration/tree/main/skills/odp-duckdb-setup).

## Steps

Inspect the file. Compare row_count to the notice, null_count to the permitted limit and both date bounds to the target day. For an empty delivery evaluate the explicit zero-row rule separately.

## Decisions and review

Exit 0 means inspection ran. Apply the supplied acceptance rule independently. With multiple reporting days, bounds cannot prove daily continuity.

## Output

Return expected and observed values, each failed condition and any undecidable rule.

## Example

```sh
open-data-products duckdb inspect scans.parquet --date-column scan_date --json
```

Four expected rows with one null and a previous-day minimum fail an all-four-on-February-10 rule.
