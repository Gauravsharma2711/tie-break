"""Fixed stdin-only interface smoke test. Run with python -I -S -B."""
import json
import sys


def deny_io(event, args):
    if event == "open" or event.startswith(("socket.", "subprocess.", "os.")):
        raise PermissionError("No external IO in score probe")


def probe(rows):
    if type(rows) is not list or len(rows) not in (2, 4, 8, 16):
        raise ValueError("Bad prefix")
    for row in rows:
        fields = {"options", "O", "Q", "R", "disposition"}
        masked = "available" in row
        if masked:
            fields.add("available")
        if set(row) != fields or row["options"] != ["A", "B"]:
            raise ValueError("Unexpected fields")
        if masked:
            flags = row["available"]
            if (type(flags) is not dict or set(flags) != set("OQR") or
                    any(flags[k] is not (row[k] is not None) for k in "OQR")):
                raise ValueError("Inconsistent source mask")
        if any(row[k] not in (("A", "B", None) if masked else ("A", "B")) for k in "OQR"):
            raise ValueError("Invalid source")
        if row["disposition"] not in ("A", "B", "defer", "timeout", "invalid",
                                      "unobserved", "interrupted"):
            raise ValueError("Unexpected outcome")
    if any(row["R"] is None for row in rows):
        return None
    return sum(row["disposition"] == row["R"] for row in rows)


if __name__ == "__main__":
    sys.addaudithook(deny_io)
    try:
        print(probe(json.loads(sys.stdin.buffer.read())))
    except (TypeError, ValueError, KeyError):
        sys.exit("Rejected projection")
