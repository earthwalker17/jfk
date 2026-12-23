# Project handoff

Read README.md, docs/STUDY.md and docs/ROADMAP.md first. If an ignored local archive is present, its local guide describes its inventory. Public work must also function in a fresh clone without it.

* Follow LANGUAGE.md. Use English for all public assets, including release notes, captions, image labels, reports, metadata, interface text and code. Keep Chinese versions under the ignored _local/ directory. Run `python tools/check_language.py` and check release assets with `--release-dir dist`.
* Use Python 3.11. Run `python reproduce.py` and `python -m unittest discover -s tests -v` from this directory. The optional image workflow requires authorized inputs. Never add raw frames, archived originals, machine paths or secrets to Git or release assets.
* Use `build/` for generated files, `dist/` for public release candidates and `_local/` for any restricted sources. Do not edit the archival snapshot in place. Inspect staged binary metadata.
* Record independent observations separately from assumptions. Preserve units, source references, frame numbering and historical coordinate definitions. Quantify sensitivity and keep failed checks.
* Regenerate scene changes with scene/make.py and check both Blender and GLB. Rebuild the English offline viewer when the model, controls or reference data change. See docs/REPRODUCE.md for commands.
* Keep the Windows working copy and GitHub source consistent. Use relative paths and leave other contributors' edits intact.
