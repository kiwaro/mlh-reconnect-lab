"""Replay consecutive document messages without applying duplicates."""
import argparse
import json
from pathlib import Path

def apply_messages(last_ack, messages):
    applied = []
    for seq, payload in messages:
        if seq <= last_ack:
            continue
        if seq != last_ack + 1:
            return applied, last_ack, last_ack + 1
        applied.append(payload)
        last_ack = seq
    return applied, last_ack, None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path, help="JSON fixture")
    args = parser.parse_args()
    try:
        fixture = json.loads(args.fixture.read_text(encoding="utf-8"))
        last_ack, messages = fixture["last_ack"], fixture["messages"]
        if type(last_ack) is not int or last_ack < 0 or not isinstance(messages, list):
            raise ValueError("last_ack must be a non-negative integer and messages an array")
        if any(not isinstance(row, list) or len(row) != 2 or type(row[0]) is not int or row[0] < 1 for row in messages):
            raise ValueError("each message needs [positive integer sequence, payload]")
    except (OSError, UnicodeError, KeyError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    applied, ack, replay = apply_messages(last_ack, messages)
    print(json.dumps({"applied": applied, "last_ack": ack, "replay_from": replay}, ensure_ascii=False))

if __name__ == "__main__":
    main()
