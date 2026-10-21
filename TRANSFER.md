# Moving this workspace to another Claude account

This archive is the full workspace as of 2026-10-21: agent kit (.claude/agents, commands), CLAUDE.md,
templates, tools, git history, and all boards including the private ones (pnBoard, med-200w),
which are gitignored and so exist only in this archive, not on GitHub.

On the new machine/account:
1. Unzip to a folder, e.g. `Documents/Project/SpongeBOB/Hardware`.
2. Open that folder in Claude Code (desktop app: Code tab → choose folder). CLAUDE.md and the
   agents in `.claude/agents/` load automatically.
3. Read `boards/med-200w/STATUS.md` first, then ask Claude to continue (e.g. `/hw-status med-200w`).
4. Toolchain paths in CLAUDE.md are for the original PC; fix them if the new machine differs.

Not included (belongs to the old account): chat history, Claude memory, and the Claude Doc
"med-200w — System Requirements Specification, Phase 1 (Standards)". Its content is the same as
`boards/med-200w/02-requirements/standards-srs.md` + `system-requirements.csv`. To move the doc
itself: open it in claude.ai → click its name → Export → Word/PDF/Markdown, or Share it with the
new account if both are in the same organization.
