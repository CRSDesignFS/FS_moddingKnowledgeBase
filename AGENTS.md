# Cotswolds FS25 modelling guide

Read Knowledge/Standards.md before modelling. Use References/StoneBarn.md for the current exercise. Check CHANGELOG.md for recent decisions.

- Inspect the current scene and selected objects first. Preserve finished assets. Work on independent geometry in a DEV_ collection. Check for shared data before editing meshes or materials.
- Apply confirmed rules within their stated scope. Observations describe a specific asset. Provisional ideas need testing. Keep rejected approaches with the reason they failed.
- When Chris teaches a technique, record its scope, steps, reason, exceptions, evidence and a repeatable check. Keep building-specific feedback in References. Update the changelog and any affected scripts. Flag conflicts explicitly.
- Report Blender checks, GIANTS Editor checks and in-game results separately. Never claim an untested export works.
- Keep reusable, tested code in Scripts and approved component locations in Components. Avoid copying large asset libraries here.
- Before relying on community edits, check upstream status when available. Flag stale or diverged copies. Only publish reviewed public material in index.md, docs/contribute.md and Knowledge/Standards.md. Keep private notes out of these files. Build with python build_docs.py using the dependencies in .github/workflows/pages.yml.
