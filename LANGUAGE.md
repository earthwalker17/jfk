# Publication language

**Publish in English. Keep Chinese editions local.** This rule applies to every public branch, downloadable asset and GitHub release maintained by the project.

## Public materials

* Use English for filenames, documentation, source comments, user interfaces, tooltips, charts, embedded text, figure legends, subtitles, video title cards, model labels, metadata, changelogs and release notes.
* Build English assets from English sources. Include English HTML and PDF editions of the reports. Preserve the measured quantities, units, reference definitions, citations and limitations when translating.
* Preserve original catalogue identifiers and links. Independent archive sites have their own publication practices.

## Private working materials

Chinese notes, versions of reports, viewers, images and working copies may be kept in the ignored `_local/` directory. Keep the original archive separate from editable derivatives. Never upload that directory, publish a zip of the working tree or use local versions as required inputs for public builds. Generate release files into a clean `dist/` directory.

## Release review

1. Run the research checks and rebuild the viewer as described in the [reproduction guide](docs/REPRODUCE.md).
2. Inspect every PDF page, map, diagram, model view and video segment. Check embedded captions, legends, controls and asset metadata. Review all text for clear English.
3. Keep [the reviewed asset list](data/provenance/reviewed-assets.csv) in sync with visual changes. Record a new SHA-256 only after checking that asset. A changed binary requires review even if the name is unchanged.
4. Stage only public files. Run `python tools/check_language.py` and `python tools/check_language.py --release-dir dist` before uploading. Check the release notes and list of attachments separately.
5. Verify published checksums, links, language and the downloadable source archive.

The automatic check detects common language mix-ups, stale local edition paths and changes to reviewed binaries. It cannot judge the language of arbitrary prose or read text in pixels. Visual and editorial review remain necessary.
