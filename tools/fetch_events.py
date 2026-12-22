"""Writes data/genshinplanner_events.json from paimon.moe's event timeline
(https://github.com/MadeBaruna/paimon-moe, MIT licence, Copyright (c) 2021 Made Baruna).

The timeline is a JavaScript file; it is read as text (never run): each event is a flat
object literal with string fields. Times are kept as written there: server time when
"server_time" is true (each region's own clock), otherwise UTC+8.
"""
import json
import re
import sys
import urllib.request

SRC = "https://raw.githubusercontent.com/MadeBaruna/paimon-moe/main/src/data/timeline.js"
OUT = "data/genshinplanner_events.json"
STR = r"""'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)"|`((?:[^`\\]|\\.)*)`"""
TIME = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$")


def field(obj: str, key: str):
    m = re.search(r"(?:^|[\s,{])" + key + r"\s*:\s*(?:" + STR + r")", obj)
    if not m:
        return None
    raw = next(g for g in m.groups() if g is not None)
    return re.sub(r"\\(.)", r"\1", raw)


def main() -> int:
    with urllib.request.urlopen(SRC, timeout=60) as r:
        text = r.read().decode("utf-8")
    events, seen = [], set()
    # Flat objects only: from "{" to the next "}" with no "{" between.
    for m in re.finditer(r"\{([^{}]*)\}", text):
        obj = m.group(1)
        name, start, end = field(obj, "name"), field(obj, "start"), field(obj, "end")
        if not name or not start or not end or not TIME.match(start) or not TIME.match(end):
            continue
        if (name, start) in seen:
            continue
        seen.add((name, start))
        e = {"name": name, "start": start, "end": end,
             "server_time": re.search(r"timezoneDependent\s*:\s*true", obj) is not None}
        url = field(obj, "url")
        if url and url.startswith("https://"):
            e["url"] = url
        events.append(e)
    if len(events) < 10:
        print(f"Only {len(events)} events found: the timeline's format may have changed.", file=sys.stderr)
        return 1
    events.sort(key=lambda e: (e["start"], e["name"]))
    out = json.dumps({"schema": 1,
                      "source": "paimon.moe event timeline (MIT licence, Copyright (c) 2021 Made Baruna)",
                      "source_url": SRC, "events": events}, indent=2, ensure_ascii=False) + "\n"
    try:
        old = open(OUT, encoding="utf-8").read()
    except FileNotFoundError:
        old = ""
    if old != out:
        open(OUT, "w", encoding="utf-8").write(out)
        print(f"{OUT}: {len(events)} events")
    else:
        print("No change.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
