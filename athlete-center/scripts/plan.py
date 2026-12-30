"""Compare inclusive local date ranges with confirmed calendar observations."""
import json
import sys
from datetime import date, datetime, timedelta, time
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def expand(rows, proposed):
    entries = {}
    for row in rows:
        start = date.fromisoformat(row["start"])
        end = date.fromisoformat(row.get("end", row["start"]))
        if start > end or (end - start).days > 365:
            raise ValueError("Expected a range of 1 to 366 days")
        kind = row["kind"]
        if kind not in ("overnight", "slot", "training", "travel", "competition"):
            raise ValueError("Unknown category")
        value = row["value"]
        if value is None:
            if proposed:
                raise ValueError("Deletion is outside this planner")
        else:
            if not isinstance(value, dict) or not value:
                raise ValueError("Expected a nonempty details object")
            if kind == "slot":
                clock = time.fromisoformat(value["time"])
                if clock.strftime("%H:%M") != value["time"]:
                    raise ValueError("Use HH:MM local time")
                zone = ZoneInfo(value["zone"])
            if kind in ("slot", "overnight", "training") and not (
                kind == "training" and value == {"rest": True}
            ):
                if not value.get("place", "").strip():
                    raise ValueError("Missing address alias")
        for offset in range((end - start).days + 1):
            day = start + timedelta(days=offset)
            if kind == "slot" and value:
                local = datetime.combine(day, clock, zone)
                if local.utcoffset() != local.replace(fold=1).utcoffset():
                    raise ValueError(f"Ambiguous or missing local time on {day}")
            key = (day.isoformat(), kind)
            if key in entries:
                raise ValueError(f"Overlapping entries for {key}. Resolve individually.")
            entries[key] = value
    return entries


def compare(data):
    current = expand(data["current"], False)
    planned = expand(data["planned"], True)
    result = []
    for key, value in sorted(planned.items()):
        if key not in current:
            action = "inspect"
        elif current[key] == value:
            action = "skip"
        elif current[key] is None:
            action = "add"
        else:
            action = "edit"
        result.append(dict(day=key[0], kind=key[1], action=action,
                           before=current.get(key), after=value))
    return result


if __name__ == "__main__":
    try:
        print(json.dumps(compare(json.load(sys.stdin)), indent=2))
    except (KeyError, TypeError, ValueError, AttributeError, ZoneInfoNotFoundError) as error:
        sys.exit(f"Check plan input: {error}")
