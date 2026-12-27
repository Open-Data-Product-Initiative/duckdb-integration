"""Exercise local Parquet inspection using real files and the installed CLI."""

from importlib.metadata import distribution
import json
import shlex
import subprocess

import duckdb
import pytest

from odp_duckdb import inspect_parquet


def write_parquet(path, query):
    with duckdb.connect() as connection:
        connection.sql(query).write_parquet(str(path))
    return path


def test_installed_skill_runs_the_plugin():
    dist = distribution("odp-duckdb")
    (skill_path,) = [
        item
        for item in dist.files
        if item.name == "SKILL.md" and item.parent.name == "odp-duckdb-inspect"
    ]
    skill = dist.locate_file(skill_path)
    example = (
        skill.read_text(encoding="utf-8")
        .split("## Example\n", 1)[1]
        .split("```sh\n", 1)[1]
        .split("\n```", 1)[0]
    )
    command = shlex.split(example)
    assert command[:3] == ["open-data-products", "duckdb", "inspect"]
    result = subprocess.run(command, cwd=skill.parent, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == {
        "schema": [
            {"name": "order_id", "type": "INTEGER"},
            {"name": "order_date", "type": "DATE"},
            {"name": "amount", "type": "DECIMAL(10,2)"},
        ],
        "row_count": 4,
        "date_coverage": {
            "column": "order_date",
            "min_date": "2025-01-02",
            "max_date": "2025-02-10",
            "non_null_count": 3,
            "null_count": 1,
        },
    }


@pytest.mark.parametrize("rows", [0, 3])
def test_empty_and_all_null_dates(tmp_path, rows):
    path = write_parquet(
        tmp_path / "dates.parquet", f"select null::date as d from range({rows})"
    )
    report = inspect_parquet(path, date_column="d")
    assert report["row_count"] == rows
    assert report["date_coverage"] == {
        "column": "d",
        "min_date": None,
        "max_date": None,
        "non_null_count": 0,
        "null_count": rows,
    }


@pytest.mark.parametrize(
    ("type_", "value", "expected"),
    [
        ("TIMESTAMP", "2025-03-31 23:59:59", "2025-03-31"),
        ("TIMESTAMPTZ", "2025-03-31 23:59:59-03", "2025-04-01"),
    ],
)
def test_timestamps_and_quoted_names(tmp_path, type_, value, expected):
    path = write_parquet(
        tmp_path / "customer's orders.parquet",
        f"select {type_} '{value}' " + 'as "when ""booked"""',
    )
    report = inspect_parquet(path, date_column='when "booked"')
    assert (
        report["date_coverage"]["min_date"]
        == report["date_coverage"]["max_date"]
        == expected
    )


def test_single_literal_file_and_physical_schema(tmp_path):
    folder = tmp_path / "year=2024"
    folder.mkdir()
    path = write_parquet(folder / "orders[1].parquet", "select date '2024-12-01' as d")
    write_parquet(folder / "orders1.parquet", "select date '1999-12-01' as d")
    report = inspect_parquet(path, date_column="d")
    assert report["row_count"] == 1
    assert report["schema"] == [{"name": "d", "type": "DATE"}]
    assert report["date_coverage"]["min_date"] == "2024-12-01"


@pytest.mark.parametrize(
    ("column", "message"),
    [
        ("missing", "column"),
        ("text_date", "DATE"),
        ("amount", "DATE"),
    ],
)
def test_invalid_selection(tmp_path, column, message):
    path = write_parquet(
        tmp_path / "bad.parquet", "select '2025-01-02' as text_date, 10 as amount"
    )
    with pytest.raises(ValueError, match=message):
        inspect_parquet(path, date_column=column)


@pytest.mark.parametrize("input_name", ["missing", "folder", "corrupt", "*.parquet"])
def test_cli_input_error(tmp_path, input_name):
    (tmp_path / "folder").mkdir()
    (tmp_path / "corrupt").write_bytes(b"not parquet")
    write_parquet(tmp_path / "real.parquet", "select date '2025-01-01' as d")
    result = subprocess.run(
        [
            "open-data-products",
            "duckdb",
            "inspect",
            str(tmp_path / input_name),
            "--date-column",
            "d",
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert not result.stdout
    assert json.loads(result.stderr)["error"]
