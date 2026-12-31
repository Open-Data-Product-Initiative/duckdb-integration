---
name: odp-duckdb-check-schema
description: Compare a Parquet delivery’s ordered names and DuckDB logical types with the recipient’s expected schema.
license: Apache-2.0
metadata:
  version: 0.1.0
  odps-display-name: Check a Parquet delivery schema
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

# Check a Parquet delivery schema

## Goal

Compare a Parquet delivery’s ordered names and DuckDB logical types with the recipient’s expected schema.

## Inputs

Local Parquet file, a date column supported by inspect, and the recipient’s schema with any column-order requirement.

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

Run inspect and compare the schema array with the declared columns. List missing and additional columns, and display both types for mismatches. Check precision and scale for decimals. Evaluate order only if the agreement requires it.

## Decisions and review

If the chosen date column is missing or incompatible the command can fail before returning any schema. Report the diagnostic instead of inventing drift details.

## Output

Return a per-column comparison and compliance with the supplied schema rules.

## Example

```sh
open-data-products duckdb inspect orders.parquet --date-column order_date --json
```

An expected DECIMAL(10,2) delivered as VARCHAR is a type mismatch even when the column name matches.
