"""Add a manual entry to the source structure change log (data/metadata/structure_changes.jsonl).

Use it for changes the comparison script cannot see, such as a changed download URL or a failure.
The entry is appended. Existing lines are never edited.
"""
import argparse
import json
from datetime import UTC, datetime

import ingest  # PROJECT_ROOT

CHANGE_LOG = ingest.PROJECT_ROOT / "data" / "metadata" / "structure_changes.jsonl"
KINDS = ["url_change", "acquisition_failure", "file_renamed", "source_retired", "other"]


def main():
    parser = argparse.ArgumentParser(description="Append a manual change log entry.")
    parser.add_argument("source_id")
    parser.add_argument("kind", choices=KINDS)
    parser.add_argument("--note", required=True, help="what happened, facts only")
    parser.add_argument("--old-url")
    parser.add_argument("--new-url")
    parser.add_argument("--by", default="Lily", help="who recorded it")
    args = parser.parse_args()

    entry = {
        "source_id": args.source_id,
        "event": "manual_note",
        "kind": args.kind,
        "recorded_utc": datetime.now(UTC).isoformat(),
        "recorded_by": args.by,
        "note": args.note,
    }
    if args.old_url:
        entry["old_url"] = args.old_url
    if args.new_url:
        entry["new_url"] = args.new_url

    CHANGE_LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(CHANGE_LOG, "a", encoding="utf-8") as log:
        log.write(json.dumps(entry) + "\n")
    print("recorded:", json.dumps(entry))


if __name__ == "__main__":
    main()