---
name: odp-duckdb-setup
description: Verify that the selected SDK environment discovers the DuckDB integration before running its workflows.
license: Apache-2.0
metadata:
  version: 0.1.0
  odps-display-name: Set up DuckDB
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

# Set up DuckDB

## Goal

Verify that the selected SDK environment discovers the DuckDB integration before running its workflows.

## Inputs

Activated project environment with Python 3.12.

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

## Steps

Use the setup command below in the same environment as the assistant. Read ok and sdk_version and inspect the inspect capability. If the root command is missing check which environment provides open-data-products.

## Decisions and review

A successful discovery check establishes local availability. A particular customer file still needs its own validation.

## Output

Report the plugin ID, SDK version, capability list and any missing prerequisite.

## Example

```sh
open-data-products duckdb setup --json
```

A ready installation returns ok: true. Capture the diagnostic and exit status if discovery fails.
