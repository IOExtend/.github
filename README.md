# IOExtend .github Repository

This repository hosts global assets, community health files, and the organization profile for [IOExtend](https://github.com/IOExtend).

- The organization profile page is rendered from [`profile/README.md`](profile/README.md).
- Assets and brand identity graphics are generated via [`tools/generate_org_assets.py`](tools/generate_org_assets.py).

## NuGet download badges

[NuGet downloads](.github/workflows/nuget-downloads.yml) is scheduled every six hours
(04:17, 10:17, 16:17 and 22:17 UTC). It also runs
on changes to the collector or workflow on `main`, and on manual dispatch.
It writes [the breakdown](https://github.com/IOExtend/.github/blob/nuget-stats/README.md)
and `downloads.json` to the separate `nuget-stats` branch. Only this repository
needs write access. Each badge reads `$.totals.<repository>` or `$.totals.IOExtend`
through [Shields](https://shields.io/badges/dynamic-json-badge).

The collector uses [NuGet search](https://learn.microsoft.com/nuget/api/search-query-service-resource)
for owner `mahach`, including prereleases and SemVer 2. It groups listed packages
by their IOExtend GitHub project URL and counts each package's `totalDownloads`
once. This includes tools, platform packages and adapters. New packages under
the same owner and project URL appear automatically. If a package disappears,
the workflow fails and keeps the last published counts until the change is reviewed.

Run `python tools/nuget_downloads.py ../nuget-preview` to preview both files in
a separate directory. Run `python -m unittest discover -s tools -p "test_nuget_downloads.py"`
to test the collector offline.

## Regenerate brand assets

Install [Pillow](https://pypi.org/project/Pillow/) in a Python 3 environment:

```sh
python -m pip install Pillow
python tools/generate_org_assets.py
```

The script writes the four 512 × 512 avatar PNGs and the 1280 × 360 banner
to this checkout's `profile/` directory, regardless of the current working directory.
To generate into a separate location instead, pass an explicit path:

```sh
python tools/generate_org_assets.py --output-dir /path/to/preview
```

Run the portability regression tests with
`python -m unittest discover -s tools -p "test_*.py"`.
