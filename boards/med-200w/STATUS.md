# med-200w — status

**Product:** home-use medical device (FDA Class II / EU MDR IIa assumed), 100–240 V AC mains, rechargeable battery, 200 W, defibrillation-proof CF skin electrodes for ECG, bio-impedance and temperature.
**Current process:** System requirements, **phase 1 = standards-derived only** (se-requirements): 190 SyR, draft, parents = standard clauses. No stakeholder needs yet (user chose system level, standards first).
**Next action:** human answers OQ-1..OQ-24 (in `02-requirements/standards-srs.md`) → se-requirements revises → phase 2 (board/element requirements). Readable doc: https://claude.ai/artifact/JTPAZ4toGojCcFGJRxkbr7

## Technical reviews (gates)
The human signs each one: `[x] Approved by <name> <date>`. Never start the next phase without it.
- [ ] SRR — System Requirements Review → requirements baseline — by ____ on ____
- [ ] PDR — Preliminary Design Review → allocated baseline (architecture, analyses, parts) — by ____ on ____
- [ ] CDR — Critical Design Review → design baseline (schematic, layout, firmware design) — by ____ on ____
- [ ] Order placed (human) — by ____ on ____
- [ ] TRR — Test Readiness Review (integration done, procedures ready) — by ____ on ____
- [ ] SAR — System Acceptance Review (verification + validation) — by ____ on ____

## Open questions
| # | Question | Raised by (process) | Owner | Answer |
|---|----------|---------------------|-------|--------|
| OQ-1..24 | See `02-requirements/standards-srs.md` § open questions (electrical class, CF vs BF, ECG use 2-27/2-25/2-47, alarms, battery, what the 200 W is, form factor, electrode contact duration, connectivity, ...) | se-requirements | human | |

## Log
<!-- newest first: date — process (agent) — what changed -->
- 2026-10-21 — documentation (doc-writer) — Claude Doc of the phase-1 SRS being filled from the source files.
- 2026-10-21 — system requirements (se-requirements) — 190 standards-derived SyR in system-requirements.csv + standards-srs.md; se_check 0 wording errors, 637 expected scope errors (clause parents, no allocation/VCRM yet), 49 warnings (46 TBD). Most values TBD-verify against purchased standards; 24 OQs, 15 assumptions.
- 2026-10-21 — orchestrator — board folder created from template.
