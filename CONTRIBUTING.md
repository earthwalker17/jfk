# Contributing

Start with the [study](docs/STUDY.md), [reproduction guide](docs/REPRODUCE.md) and [open questions](docs/ROADMAP.md). A well-documented unsuccessful replication is useful.

## Report a discrepancy

Open an [issue](https://github.com/earthwalker17/jfk/issues) with the release or commit, operating system, dependency versions, command, input identifiers and hashes, relevant output rows, expected result and observed difference. For a historical correction, include the archive identifier, edition, printed page or paragraph and a stable link. Provide coordinates or text descriptions in place of restricted images.

## Propose a change

1. Branch from `main`. Keep one scientific question or software change per pull request.
2. Declare the units, reference frame, source of each parameter and which data were used for calibration. Separate fitted, withheld and independently acquired observations.
3. Retain the prior baseline until a change is justified. Include a before/after table and explain differences. Keep failed cases and describe any choices made after seeing the results.
4. Run `python reproduce.py` and `python -m unittest discover -s tests -v`. When changing the viewer, rebuild the English viewer and check each preset. Explain which optional inputs you could access.
5. Keep source, documentation and generated outputs in sync. Inspect file metadata and the staged changes for private paths and restricted material. Follow [RIGHTS.md](RIGHTS.md).

Use English throughout public assets. Keep Chinese versions local. Follow the [publication language policy](LANGUAGE.md) and run `python tools/check_language.py` after staging changes. Label simulations and renderings clearly. Cite any AI-assisted processing and disclose where it changes a measurement. Do not present generated detail as photographic evidence.

By contributing, you agree to license your original contribution under the applicable project terms and confirm you have the right to share it.
