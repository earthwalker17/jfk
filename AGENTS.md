# Project handoff

Read README.md, docs/STUDY.md and docs/ROADMAP.md first. If an ignored local archive is present, _local/README.zh.md describes its inventory. Public work must also function in a fresh clone without it.

* Work in English for shared methods and code. Preserve the Chinese reports and note material differences between language editions.
* Use Python 3.11. Run `python reproduce.py` and `python -m unittest discover -s tests -v` from this directory. The optional image workflow requires authorized inputs. Never add raw frames, archived originals, machine paths or secrets to Git or release assets.
* Use `build/` for generated files, `dist/` for public release candidates and `_local/` for any restricted sources. Do not edit the archival snapshot in place. Inspect staged binary metadata.
* Record independent observations separately from assumptions. Preserve units, source references, frame numbering and historical coordinate definitions. Quantify sensitivity and keep failed checks.
* Regenerate scene changes with scene/make.py and check both Blender and GLB. Rebuild both offline viewers when the model, controls or reference data change. See docs/REPRODUCE.md for commands.
* Keep the Windows working copy and GitHub source consistent. Use relative paths and leave other contributors' edits intact.
