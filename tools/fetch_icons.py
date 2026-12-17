"""Downloads every icon listed in data/genshinplanner_icons.json that icons/ doesn't have
yet, from the community game-asset hosts (tried in order), and writes MISSING_ICONS.md
with any that no host has yet. Run by the "Icons" GitHub Action; also works locally:

    python tools/fetch_icons.py
"""
import json
import pathlib
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOSTS = [
    "https://gi.yatta.moe/assets/UI/{}.png",
    "https://enka.network/ui/{}.png",
]
PNG = b"\x89PNG\r\n\x1a\n"


def fetch(name):
    for host in HOSTS:
        url = host.format(name)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "GenshinPlanner-icons/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read()
            if body.startswith(PNG):
                return body
        except Exception as e:  # 404s and timeouts: try the next host
            print(f"  {name}: {url}: {e}", file=sys.stderr)
    return None


def main():
    listed = json.loads((ROOT / "data" / "genshinplanner_icons.json").read_text(encoding="utf-8"))
    icons = ROOT / "icons"
    icons.mkdir(exist_ok=True)
    wanted = sorted(set(listed["icons"]))
    todo = [n for n in wanted if not (icons / f"{n}.png").exists()]
    print(f"{len(wanted)} icons listed, {len(todo)} not in icons/ yet")
    missing = []
    for i, name in enumerate(todo, 1):
        body = fetch(name)
        if body is None:
            missing.append(name)
        else:
            (icons / f"{name}.png").write_bytes(body)
        if i % 50 == 0:
            print(f"  {i}/{len(todo)}")
        time.sleep(0.05)
    report = ROOT / "MISSING_ICONS.md"
    if missing:
        lines = [
            "# Icons not available yet",
            "",
            f"Game data {listed.get('game_version', '?')} uses these icons, but no host has them yet",
            "(usually for a day or two after a patch). The Icons action tries again every day.",
            "",
        ] + [f"- {n}" for n in missing]
        report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    elif report.exists():
        report.unlink()
    print(f"downloaded {len(todo) - len(missing)}, still missing {len(missing)}")


if __name__ == "__main__":
    main()
