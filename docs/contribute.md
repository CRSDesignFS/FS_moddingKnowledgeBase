# Contribute a fix

Sign in to GitHub and choose the pencil on the page you want to improve. If GitHub offers to create a fork, accept it to work on your own copy. Submit a pull request targeting main so the maintainer can review your change.

## What to include

- Describe the symptom, affected assets, tool versions and any exceptions.
- Give the steps in order and explain why they help. Include failed approaches and their effects.
- Give a repeatable check and the expected result. Report Blender, GIANTS Editor and in-game results separately. Mark skipped checks as untested.
- Share only material you have permission to publish. Remove private paths and personal details.

## Adding a guide

Commit a reviewed Markdown file under `docs/general-tooling-and-setup/`, `docs/vehicles-and-tools/`, `docs/placeables-and-props/` or `docs/map-making/`. Use lowercase hyphenated filenames such as `seed-placement.md`. Nested folders become groups. The build adds tracked guides to site navigation and the homepage. After a successful main build, GitHub Actions updates Pages CMS. Run `python sync_guides.py` locally after staging files to preview the configuration.

Treat these folders as public. Keep project notes outside them and out of Git. Excluding a file from navigation cannot hide a file committed to a public repository.

## How we label evidence

**Experimental** techniques need testing. **Documented** behaviour needs a link to the relevant official guidance. **Verified** fixes have been reproduced or confirmed within the stated scope. **Rejected** approaches include the reason they failed.

Propose new techniques as experimental until the maintainer confirms the evidence. Once a change is merged, the next successful deployment publishes it.
