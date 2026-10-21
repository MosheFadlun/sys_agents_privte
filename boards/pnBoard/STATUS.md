# pnBoard — status

**Layout:** (migrated 2026-10-21). Legacy goals kept in `01-stakeholder/source-goals-legacy.md`.
**Current process:** Stakeholder needs & requirements done by `se-stakeholder` (41 needs, 56 StR, 28 with TBD).
Preliminary design ahead of the gates, at the user's request: BOM in `05-design/parts/`, schematic in
`05-design/schematic/pnboard.kicad_sch`; items to verify in `08-verification/design-reviews/schematic.md`.
**Next action:** user answers the round-1 questions (OQ-1, 5–9, 13–15, 23, 25–27) → `se-stakeholder` updates → `se-requirements` → SRR.

## Technical reviews (gates)
The human signs each one: `[x] Approved by <name> <date>`.
- [ ] SRR — System Requirements Review → requirements baseline — by ____ on ____
- [ ] PDR — Preliminary Design Review → allocated baseline — by ____ on ____
- [ ] CDR — Critical Design Review → design baseline — by ____ on ____
- [ ] Order placed (human) — by ____ on ____
- [ ] TRR — Test Readiness Review — by ____ on ____
- [ ] SAR — System Acceptance Review — by ____ on ____

## Decided goals (source of N/StR; see the G-xx → StR map in 01-stakeholder/)
| # | Goal | Date |
|---|------|------|
| G-01 | Li-ion battery, 45 mAh | 2026-10-18 |
| G-02 | IMU: TDK ICM-42605 (6-axis) | 2026-10-18 |
| G-03 | MCU: Nordic nRF54L15 | 2026-10-18 |
| G-04 | nRF54L15 package: WLCSP | 2026-10-18 |
| G-05 | Sessions of 1.5 h, IMU at 1000 sps; stream over BLE or store locally and send at session end | 2026-10-18 |
| G-06 | After 6 months of standby, still enough charge for one 1.5 h session → standby target ≤ 3 µA total | 2026-10-18 |
| G-07 | Some algorithms run on the device | 2026-10-18 |
| G-08 | No external flash: raw data streamed over BLE | 2026-10-18 |
| G-09 | PMIC: Nordic nPM1304 (charger + bucks + load switches + fuel gauge) | 2026-10-18 |
| G-10 | UART TX/RX test pads for production-line debugging | 2026-10-18 |
| G-11 | Case holds 2 sensors and charges them through contacts; in the case (VBUS present) the sensor does not operate | 2026-10-18 |
| G-12 | UX/UI as the current uSensor, HW V2.0 variant (pm_firmware/docs/UI_UX_REQUIREMENTS.md): 1 RGB LED + 1 button, no display/buzzer/haptics | 2026-10-18 |

## Open questions
| # | Question | Raised in | Owner | Answer |
|---|----------|-----------|-------|--------|
| OQ-1 | What is the device, who uses it, what problem does it solve? | goals | human | |
| OQ-2 | Must-have functions, sensors and peripherals? | goals | human | |
| OQ-3 | How is the battery charged (USB-C, pogo pins, wireless, external charger)? Does the cell have its own protection PCM? | G-01 | human | **Case contacts** (→ G-11); PCM → OQ-17 |
| OQ-4 | Battery-life target between charges, and the usage duty cycle? | G-01 | human | **6 months standby + one 1.5 h session** (→ G-06) |
| OQ-5 | Wireless: BLE? Required range? | goals | human | |
| OQ-6 | Max board size, enclosure, connector/button positions? | goals | human | |
| OQ-7 | Operating and charging temperature range, IP rating, ESD exposure? | goals | human | |
| OQ-8 | Quantity, target BOM cost, assembly house, deadline? | goals | human | |
| OQ-9 | What measurable bench results make the prototype accepted? | goals | human | |
| OQ-10 | IMU use: accel only or accel+gyro, sample rate (ODR), continuous or on-motion, data stored on the device or streamed over BLE? | G-02 | human | |
| OQ-11 | nRF54L15 package: QFN48 (6x6 mm, easier assembly) or WLCSP (smaller)? | G-03 | human | **WLCSP** (→ G-04) |
| OQ-12 | Default mode: live BLE streaming, local storage + offload at the end, or both? Local storage needs ≥ 64 MB external flash. | G-05 | human | **No flash → live streaming** (→ G-08) |
| OQ-13 | How many 1.5 h sessions per charge (or per day)? "Very low power" = long standby between sessions? | G-05, OQ-4 | human | partial: at least 1 session after 6 months of standby (G-06); typical sessions per charge still open |
| OQ-14 | Which IMU channels and resolution are needed at 1000 sps (accel+gyro, 16-bit)? Is any compression or downsampling acceptable? | G-05 | human | |
| OQ-15 | How does the device wake from standby to start a session: button, magnet (reed/Hall), motion (IMU wake-on-motion, costs µA), plugging into the charger, or a phone command (needs advertising, costs µA)? | G-06 | human | |
| OQ-16 | Which algorithms run on the device (filtering, orientation/sensor fusion, event or step detection, ML model)? Real-time during the session or after it? Do their results replace the raw data or come in addition? Is there an existing implementation (Python/C/MATLAB) and how heavy is it? | G-07 | human | |
| OQ-17 | Battery supplier/size; its protection circuit (PCM) quiescent current must be < 1 µA for G-06 | G-01, G-06 | agent | |
| OQ-18 | Case: does it charge the sensors (pogo pins, VBUS present = in case, no magnet needed) or is it passive storage (magnet needed)? Must the case tell left/right sensors apart? | G-11 | human | **Charges through contacts**; left/right identification still open |
| OQ-19 | If the case battery is empty (no VBUS), a sensor in the case looks "out". Accept a firmware fallback (no motion for N minutes → ship mode)? | G-11 | human | |
| OQ-20 | Can the nPM1304 LED drivers dim (PWM/current setting), or only on/off? If on/off: nRF PWM + 3 N-FETs, or change the dim/amber states to blink patterns? | G-12 | agent (datasheet) → human (choice) | |
| OQ-21 | Button wiring to nPM1304 SHPHLD + nRF GPIO; nPM1304 long-press reset time must exceed the 3 s shutdown gesture | G-12 | agent | |
| OQ-22 | Engineering serial mode (uSensor: USB CDC): drop it, or map it to the UART test pads / BLE? | G-12, G-10 | human | |
| OQ-24 | New LED color/blink table for pnBoard (states incl. in the case/charging). Needed before OQ-20 can be closed: if it has no dim/mixed colors, the nPM1304 on/off drivers are enough | G-12 | human | |
| OQ-25 | Acceptable data loss when the BLE link drops during a session (e.g. 0 % or < 1 % of samples)? | se-stakeholder (StR-005, MOE-2) | human | |
| OQ-26 | Longest acceptable time to fully charge two sensors in the case? | se-stakeholder (StR-020, MOE-6) | human | |
| OQ-27 | Target markets (EU, US, ...) → radio approvals, battery and e-waste rules; field firmware update over BLE required? | se-stakeholder (StR-047, StR-050) | human | |
| OQ-23 | What state is "on" after leaving the case or a button press: advertise continuously (500 ms, uSensor) until a session, with a timeout back to ship mode? Timeout length? | G-12, G-06 | human | |

## Log
<!-- newest first: date — stage — what changed -->
- 2026-10-21 — stakeholder needs (se-stakeholder) — ConOps (12 scenarios, 7 MOEs), 41 needs, 56 StR (28 TBD) from G-01..G-12; OQ-25..27 added. se_check: StR quality/trace OK; 112 expected downstream errors (no SyR/validation yet).
- 2026-10-21 — migration (orchestrator) — moved to systems-engineering layout: 02-parts → 05-design/parts, 03-schematic → 05-design/schematic (regenerated: 53 parts, checks unchanged), schematic findings → 08-verification/design-reviews/schematic.md, 00-goals → 01-stakeholder/source-goals-legacy.md.
- 2026-10-19 — stage 3 (preliminary) — schematic drafted: nRF54L15 CSP47 + nPM1304 CSP + ICM-42605 (SPI) + RGB LED + button + charge pads + SWD/UART pads; 53 parts; SKiDL ERC 0/0, netlist check 0 errors, KiCad ERC 1 waiver (nRESET); P-01..P-10 to verify.
- 2026-10-18 — stage 0 — G-12 amended: user will define pnBoard's own LED colors/blink patterns (OQ-24); uSensor table is reference only.
- 2026-10-18 — stage 0 — G-12 UX/UI = uSensor HW V2.0 (from pm_firmware docs); hardware consequences in goals; OQ-20 to OQ-23 added.
- 2026-10-18 — stage 2 (preliminary) — case charges through contacts → in-case = VBUS present; TMR switch + magnets removed; J1 = charging contacts; OQ-3 answered, OQ-19 added.
- 2026-10-18 — stage 2 (preliminary) — G-10 (UART production pads) and G-11 (in-case = off, 2 per case) added; TMR136x switch + case magnets + 6 test pads in BOM; OQ-18 added.
- 2026-10-18 — stage 2 (preliminary) — status LED = Würth 150044M155260 RGB (user), on the nPM1304 LED sinks; note: ~100 µA per enabled LED driver.
- 2026-10-18 — stage 2 (preliminary) — PMIC changed nPM1100 → nPM1304 (G-09); TPS22916C removed (IMU switched by the nPM1304 load switch).
- 2026-10-18 — stage 2 (preliminary) — BOM drafted: NRF54L15-CAAA-R, ICM-42605 (lifecycle unverified), nPM1100, TPS22916C, 45 mAh cell; no external flash (G-08); OQ-17 added.
- 2026-10-18 — stage 0 — G-07 (on-device algorithms) recorded; OQ-16 added.
- 2026-10-18 — stage 0 — G-06 (6-month standby, then one session; standby ≤ 3 µA) recorded; OQ-4 answered; OQ-15 added.
- 2026-10-18 — stage 0 — G-04 (WLCSP) and G-05 (1.5 h @ 1000 sps sessions) recorded; OQ-11 answered; OQ-12 to OQ-14 added.
- 2026-10-18 — stage 0 — power goal "very low power" recorded; OQ-4 still needs a figure.
- 2026-10-18 — stage 0 — G-03 (nRF54L15) recorded; OQ-11 added.
- 2026-10-18 — stage 0 — G-02 (ICM-42605 IMU) recorded; OQ-10 added.
- 2026-10-18 — stage 0 — board created from template; G-01 (45 mAh Li-ion) recorded; 9 open questions.
