"""Render a verified point-in-time project export as Markdown."""

import argparse
from datetime import date
import json
import math
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


DEDUCTIONS = ("holiday", "pto", "overhead")
CATEGORIES = ("strategic", "KTLO", "OE")


def require_text(record, *keys):
    for key in keys:
        if not isinstance(record[key], str) or not record[key].strip():
            raise ValueError(f"{key} must contain text")


def require_hours(record, *keys):
    for key in keys:
        value = record[key]
        if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            raise ValueError(f"{key} must be a finite nonnegative number")


def require_rows(data, key):
    if not isinstance(data[key], list):
        raise ValueError(f"{key} must be a list of records")
    if any(not isinstance(row, dict) for row in data[key]):
        raise ValueError(f"{key} must contain only records")


def require_unique(rows, key):
    values = [row[key].strip().casefold() for row in rows]
    if len(values) != len(set(values)):
        raise ValueError(f"Duplicate {key}")


def validate(data):
    if not isinstance(data, dict):
        raise ValueError("Expected a project record")
    require_text(data, "project_id", "project_name", "timezone", "position",
                 "baseline_source", "forecast_source", "coverage")
    for field in ("period_start", "cutoff", "baseline", "forecast"):
        date.fromisoformat(data[field])
    if date.fromisoformat(data["period_start"]) > date.fromisoformat(data["cutoff"]):
        raise ValueError("Reporting period ends before it starts")
    try:
        ZoneInfo(data["timezone"])
    except ZoneInfoNotFoundError as error:
        raise ValueError("Unknown reporting timezone") from error

    for key in ("items", "supply", "demand"):
        require_rows(data, key)
    for item in data["items"]:
        require_text(item, "id", "title", "status", "owner", "evidence")
        date.fromisoformat(item["due"])
        if "conflict" in item:
            require_text(item, "conflict")
    require_unique(data["items"], "id")

    if not data["supply"]:
        raise ValueError("Supply must include at least one engineer")
    for engineer in data["supply"]:
        require_text(engineer, "engineer")
        require_hours(engineer, "gross", *DEDUCTIONS)
        if math.fsum(engineer[key] for key in DEDUCTIONS) > engineer["gross"]:
            raise ValueError(f"Deductions exceed gross hours for {engineer['engineer']}")
    require_unique(data["supply"], "engineer")

    for work in data["demand"]:
        require_text(work, "category", "workstream")
        if work["category"] not in CATEGORIES:
            raise ValueError(f"Unknown work category: {work['category']}")
        require_hours(work, "hours")


def capacity(data):
    totals = {key: math.fsum(row[key] for row in data["supply"])
              for key in ("gross", *DEDUCTIONS)}
    net = totals["gross"] - math.fsum(totals[key] for key in DEDUCTIONS)
    by_category = {category: math.fsum(row["hours"] for row in data["demand"]
                                       if row["category"] == category)
                   for category in CATEGORIES}
    demand = math.fsum(by_category.values())
    rows = [
        ("Gross", totals["gross"]), ("Holidays", totals["holiday"]),
        ("PTO", totals["pto"]), ("Overhead", totals["overhead"]),
        ("Net capacity", net), *by_category.items(), ("Total demand", demand),
        ("Headroom" if net >= demand else "Shortfall", abs(net - demand)),
    ]
    lines = [f"# {data['project_id']} capacity", "",
             f"{data['period_start']} to {data['cutoff']} · {data['timezone']}", "",
             "| Measure | Engineer-hours |", "| --- | ---: |"]
    lines.extend(f"| {label} | {hours:g} |" for label, hours in rows)
    return "\n".join(lines)


def cell(value):
    return " ".join(value.splitlines()).replace("|", r"\|")


def weekly(data):
    variance = (date.fromisoformat(data["forecast"]) -
                date.fromisoformat(data["baseline"])).days
    lines = [
        f"# {data['project_name']} weekly review", "",
        f"{data['project_id']} · {data['period_start']} to {data['cutoff']} · {data['timezone']}",
        "", data["position"], "",
        f"- Approved baseline {data['baseline']} ({data['baseline_source']})",
        f"- Current forecast {data['forecast']} ({data['forecast_source']})",
        f"- Variance {variance:+d} calendar days", "",
        "| Item | Status | Owner | Due | Evidence |", "| --- | --- | --- | --- | --- |",
    ]
    for item in data["items"]:
        values = [f"{item['id']} · {item['title']}", item["status"],
                  item["owner"], item["due"], item["evidence"]]
        lines.append("| " + " | ".join(map(cell, values)) + " |")
    conflicts = [f"- {item['id']} · {item['conflict']} {item['owner']} to reconcile."
                 for item in data["items"] if item.get("conflict")]
    if conflicts:
        lines.extend(["", "## Evidence to reconcile", "", *conflicts])
    lines.extend(["", "## Coverage", "", data["coverage"]])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate", "weekly", "capacity"))
    parser.add_argument("export", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.export.read_text(encoding="utf-8"))
        validate(data)
        if args.command == "validate":
            print(f"Validated {data['project_id']}")
        else:
            render = weekly if args.command == "weekly" else capacity
            print(render(data))
    except (KeyError, ValueError, TypeError, OSError, OverflowError) as error:
        parser.exit(2, f"Invalid project export: {error}\n")


if __name__ == "__main__":
    main()
