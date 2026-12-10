# AGENTS.md

## Scope

- This repository contains IOExtend organization assets, the organization profile (`profile/README.md`), and shared community health files. For a library or tool, operate in its own repository and read its local `AGENTS.md` and `CONTRIBUTING.md`; this file applies to `.github` itself.
- Read `README.md`, `CONTRIBUTING.md`, and relevant community health files before editing. Check open issues and PRs for overlapping work. Keep changes focused and avoid altering unrelated public policies, workflows or branding.

## Documentation and assets

- Verify claims in `profile/README.md` against each project’s current README, API documentation and published releases/packages. Distinguish implementation on `main` from released features, and partial support from verified interoperability. Check links, package names and badges when modifying them.
- The source for the profile graphics is `tools/generate_org_assets.py` (Python, NumPy, Pillow). For a generator or graphics change, inspect the generator and its configured output first; run it in a disposable location with an appropriate output directory, then check the generated PNG dimensions, transparency, visual appearance and pixel-level differences from the previous assets. Do not run a machine-specific output path unchanged. Commit only intentional generated-asset changes.
- For documentation-only changes, inspect the Markdown rendering, verify affected links and paths, and review the final diff. Report actual checks and anything not run; do not claim a build or test pass without evidence.

## Clean-room and privacy

- Follow `CONTRIBUTING.md`: write independently using documented specifications and authorized interoperability evidence. Do not incorporate vendor code, SDK internals, binaries, decompiled or leaked sources, or code copied from another implementation.
- Do not commit customer models, confidential data, private sample details or personal data. Use synthetic test inputs where applicable and your GitHub noreply email. Respect the repository MIT license.

## Pull requests

Describe the problem, intended change and actual verification. Keep edits reviewable and preserve existing contributor attribution. Do not merge, publish releases, alter organization permissions or publish packages without separate maintainer approval.
