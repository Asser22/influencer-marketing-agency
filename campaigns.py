"""Build a campaign brief or review upcoming deliverables from a local CSV."""
import argparse
import csv
from datetime import date
from pathlib import Path

FIELDS = ("campaign", "creator", "brand", "status", "due", "deliverable")

def read_campaigns(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if not set(FIELDS).issubset(reader.fieldnames or []):
            raise ValueError("Required columns: " + ", ".join(FIELDS))
        rows = []
        for row in reader:
            if any(not (row.get(field) or "").strip() for field in FIELDS):
                raise ValueError(f"Missing field on line {reader.line_num}")
            row = {key: row[key].strip() for key in FIELDS}
            row["due"] = date.fromisoformat(row["due"])
            rows.append(row)
        return sorted(rows, key=lambda row: row["due"])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    command = parser.add_subparsers(dest="action", required=True)
    schedule = command.add_parser("schedule")
    schedule.add_argument("--through", type=date.fromisoformat)
    brief = command.add_parser("brief")
    brief.add_argument("campaign")
    args = parser.parse_args()
    try:
        rows = read_campaigns(args.csv)
    except (OSError, ValueError) as error:
        parser.exit(1, str(error) + "\n")
    if args.action == "schedule":
        for row in rows:
            if not args.through or row["due"] <= args.through:
                print("{due} | {campaign} | {creator} | {deliverable} | {status}".format(**row))
    else:
        entries = [row for row in rows if row["campaign"].casefold() == args.campaign.casefold()]
        if not entries:
            parser.exit(1, "Campaign not found. Use schedule to list campaign names.\n")
        print("# " + entries[0]["campaign"])
        for row in entries:
            print("\n## {creator} × {brand}\n\nDeliverable: {deliverable}\n\nDue: {due}\n\nStatus: {status}".format(**row))

if __name__ == "__main__":
    main()
