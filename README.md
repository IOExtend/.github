# IOExtend .github Repository

This repository hosts global assets, community health files, and the organization profile for [IOExtend](https://github.com/IOExtend).

- The organization profile page is rendered from [`profile/README.md`](profile/README.md).
- Assets and brand identity graphics are generated via [`tools/generate_org_assets.py`](tools/generate_org_assets.py).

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
