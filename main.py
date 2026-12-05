"""Four-line game pitch: read the pitch, validate its structure, deliver it."""

import json
import os

PITCH_MAX = 800
REQUIRED_LINES = 4


def read_pitch():
    folder = os.path.dirname(os.path.abspath(__file__))
    handle = open(os.path.join(folder, "entry.txt"), encoding="utf-8")
    body = handle.read().rstrip("\n")
    handle.close()
    return body


def validate_structure(body):
    lines = [ln for ln in body.split("\n") if ln.strip()]
    verdict = {
        "line_count": len(lines),
        "count_ok": len(lines) == REQUIRED_LINES,
        "size_ok": len(body) <= PITCH_MAX,
        "named": bool(lines and lines[0].strip()),
    }
    verdict["structurally_sound"] = verdict["count_ok"] and verdict["size_ok"]
    return verdict


def deliver(body):
    bay = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(bay, exist_ok=True)
    with open(os.path.join(bay, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(body + "\n")
    return True


if __name__ == "__main__":
    body = read_pitch()
    verdict = validate_structure(body)
    verdict["bytes"] = len(body.encode("utf-8"))
    verdict["headline"] = body.split("\n")[0][:60]
    verdict["delivered"] = deliver(body)
    print(json.dumps(verdict))
