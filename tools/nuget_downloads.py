"""Collect IOExtend NuGet downloads and render the public badge data."""

import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import urlopen


def fetch_json(url):
    with urlopen(url, timeout=30) as response:
        return json.load(response)


def search_packages():
    index = fetch_json("https://api.nuget.org/v3/index.json")
    endpoint = next(resource["@id"] for resource in index["resources"]
                    if resource["@type"] == "SearchQueryService"
                    and resource["@id"].startswith("https://"))
    query = urlencode({"q": "owner:mahach", "prerelease": "true",
                       "semVerLevel": "2.0.0", "take": 1000})
    result = fetch_json(f"{endpoint}?{query}")
    if len(result["data"]) != result["totalHits"]:
        raise ValueError("Incomplete NuGet search results")
    return result["data"]


def group_packages(packages):
    projects = {}
    seen = set()
    for package in packages:
        match = re.fullmatch(r"https://github\.com/IOExtend/([A-Za-z0-9_][A-Za-z0-9_.-]*)/?",
                             package.get("projectUrl") or "")
        if not match:
            continue
        name = package["id"]
        count = package["totalDownloads"]
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", name) or name.lower() in seen:
            raise ValueError(f"Invalid or duplicate package ID: {name!r}")
        if type(count) is not int or count < 0:
            raise ValueError(f"Invalid download count for {name}")
        seen.add(name.lower())
        projects.setdefault(match[1], {})[name] = count
    if not projects or "IOExtend" in projects:
        raise ValueError("Expected packages for distinct IOExtend repositories")
    return projects


def write_stats(projects, directory):
    data = directory / "downloads.json"
    report = directory / "README.md"
    if report.exists() and not data.exists():
        raise FileExistsError(f"Refusing to overwrite an unrelated {report}")
    if data.exists():
        previous = json.loads(data.read_text(encoding="utf-8"))["packages"]
        for repo, packages in previous.items():
            missing = packages.keys() - projects.get(repo, {}).keys()
            if missing:
                raise ValueError(f"Missing packages for {repo}: {sorted(missing)}")

    totals = {repo: sum(packages.values()) for repo, packages in projects.items()}
    totals["IOExtend"] = sum(totals.values())
    lines = ["# IOExtend NuGet downloads", "",
             f"**{totals['IOExtend']:,} downloads** across all listed packages.", ""]
    for repo, packages in sorted(projects.items()):
        lines.extend([f"## {repo}", "", "| Package | Downloads |", "| --- | ---: |"])
        for name, count in sorted(packages.items()):
            lines.append(f"| [{name}](https://www.nuget.org/packages/{name}) | {count:,} |")
        lines.extend([f"| **Total** | **{totals[repo]:,}** |", ""])

    directory.mkdir(parents=True, exist_ok=True)
    payload = {"totals": totals, "packages": projects}
    data.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    report.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    write_stats(group_packages(search_packages()), args.output_dir)
