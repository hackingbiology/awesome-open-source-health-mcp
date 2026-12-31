# Contribute

## What belongs here
- open source, with a recognised licence file
- about the health of a person, or data that health software needs
- has an MCP server, described in its README
- its code is public and can be read

Commercial services without open code do not belong here.

## Add or correct a project
1. Edit `data/projects.json`. Each function is `yes`, `partial` or `not_found`. Write `yes` only if you saw it in the README or in the code of that version. `not_found` does not mean that it is missing.
2. In `analysis`, write the version, the commit and the day you read it, and how: `README and source code read; not installed`, or `installed and tried`.
3. Say what a person can do in plain words, and at least one limit.
4. Run `python3 scripts/render.py`. Do not edit `README.md` or `projects/` by hand.
5. Open a pull request. If you are the author of the project, say so.

A new release does not change an analysis. The list marks it as older until somebody reads the new version.
