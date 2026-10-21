# pnBoard: concept of operations (ConOps)

Process: Stakeholder needs and requirements definition (ISO/IEC/IEEE 15288 §6.4.2), run 2026-10-21.
Sources: `source-goals-legacy.md` (G-01 to G-12, user 2026-10-18), `STATUS.md` open questions OQ-1 to OQ-24,
uSensor UX reference `SoftwareDev/pm_firmware/docs/UI_UX_REQUIREMENTS.md` + `UI_UX_README.md` (HW V2.0 variant).
Needs: `needs.csv` (N-xxx). Stakeholder requirements: `stakeholder-requirements.csv` (StR-xxx).

## Mission / purpose
**Assumption, to confirm (OQ-1):** pnBoard is the electronics of a Playermaker wearable sports sensor,
the successor of the uSensor. A player wears it during a training session or match. It samples a 6-axis
IMU (ICM-42605, G-02) at 1000 samples/s for sessions of 1.5 h (G-05), streams the raw data live over BLE
to a phone or gateway running the companion app (G-08: no external flash), and runs some algorithms on
the device (G-07). Between sessions it sits in a two-sensor charging case (G-11), or in storage for up to
6 months and must still run one full session afterwards (G-06).

Fixed by the user (constraints, not up for trade): 45 mAh Li-ion (G-01), ICM-42605 (G-02), nRF54L15 (G-03)
in WLCSP (G-04), nPM1304 PMIC (G-09), no external flash (G-08), UART + power + SWD production pads (G-10),
case with charging contacts (G-11), uSensor HW V2.0 UX: 1 RGB LED, 1 button, no display/buzzer/haptics,
no BLE pairing (G-12). LED colors and blink patterns are **not** fixed: the user will define them (OQ-24).

Out of scope for this run: firmware tasks (firmware work is on hold, user decision); the case itself
(an interfacing system, only its interface to the sensor is captured).

## Stakeholders
| Stakeholder | Role | Interest / concern |
|---|---|---|
| Product owner (Playermaker, user) | Decides goals, accepts the prototype | Fixed parts (G-01..G-04, G-09), UX parity with uSensor V2.0 (G-12), on-device algorithms (G-07), acceptance criteria (OQ-9) |
| Player (end user) | Wears the sensor, takes it from / returns it to the case, presses the button | Sensor works after long storage (G-06), simple button gestures (G-12), readable LED status, comfort/size (OQ-6), survives sport conditions (OQ-7) |
| Coach / companion app (phone or gateway) | Finds, connects to and receives data from the sensors | Live 1000 sps stream for 1.5 h (G-05, G-08), no pairing, known BLE name (G-12), battery % and button events (G-12), range (OQ-5), data completeness (new question) |
| Charging case (interfacing system) | Holds and charges two sensors through contacts | VBUS + GND contacts (G-11); sensor does not operate in the case; left/right identity (OQ-18); empty-case fallback (OQ-19) |
| Production line / contract manufacturer | Assembles, programs and tests each board | WLCSP assembly capability (G-04, OQ-8); UART, power and SWD pads for a pogo-pin fixture (G-10) |
| Logistics / warehouse | Stores and ships finished sensors | 6-month storage with charge left for one session (G-06); Li-ion transport rules (UN 38.3) |
| Service / engineering | Diagnoses returned or engineering units | Engineering serial mode by 3x long-click (G-12), its interface without USB (OQ-22) |
| Compliance (radio, battery safety, end of life) | Certifies the product for sale | Radio approvals + Bluetooth qualification, cell protection (OQ-17), battery/WEEE disposal; target markets not given (new question) |
| Business | Funds and schedules the product | Quantity, BOM cost, assembly house, deadline (OQ-8) |

## Operational scenarios
States used below (names only; exact definitions come from OQ-15/OQ-23): **storage** (lowest-power state
outside the case, e.g. nPM1304 ship mode or System OFF), **in-case** (charging power present, not operating),
**on** (out of the case, advertising, no session), **session** (sampling + streaming).

| ID | Phase | Scenario | Type | Needs | Open |
|---|---|---|---|---|---|
| OS-01 | Manufacture + test | The CM assembles the board (WLCSP nRF54L15), places it on a pogo-pin fixture that contacts power, GND, SWD and UART TX/RX pads, programs it over SWD, reads test results over UART, then puts it in storage state. | normal | N-010, N-012, N-013 | OQ-8 (assembler, quantity) |
| OS-02 | Ship / store | Sensors leave the factory charged and in the storage state, ship as a Li-ion product, and sit up to 6 months in a warehouse or at the customer. | normal | N-006, N-034, N-040 | OQ-7 (storage temperature), OQ-17 |
| OS-03 | Use: start-up | The player removes the sensor from the case (charging power disappears) or presses the button from full power-off. The sensor turns on, advertises as `Soccer<last 2 MAC bytes>`, and the coach's app connects with no pairing and reads battery %. If nobody connects, the sensor returns to storage after a timeout. | normal | N-015, N-018, N-024, N-025, N-026, N-030 | OQ-15, OQ-23 |
| OS-04 | Use: session | The player wears the sensor for a 1.5 h session. It samples the IMU at 1000 samples/s, streams raw data live over BLE, and runs the on-device algorithms. The player ends the session by holding the button 3 s (shutdown + end session) or by returning the sensor to the case. | normal | N-001..N-005, N-020 | OQ-1, OQ-5, OQ-14, OQ-16 |
| OS-05 | Charge | Between sessions the player puts both sensors in the case. Charging power on the contacts charges each sensor; the sensor stays non-operating while in the case. | normal | N-014, N-015, N-029 | OQ-13, OQ-18, charge time (new) |
| OS-06 | Use: battery check | The player clicks the button; the LED shows a one-shot battery-level indication and the app receives press/release events. | normal | N-019, N-026, N-027 | OQ-24 (pattern) |
| OS-07 | Use: degraded link | During a session the BLE link drops (distance, body shadowing, phone busy). The sensor keeps sampling; data during the dropout is buffered in internal RAM or lost; the link recovers. | degraded | N-003, N-041 | acceptable loss (new), OQ-5 |
| OS-08 | Use: battery empty | The battery reaches 3150 mV during a session with no charging power. The sensor ends the session and shuts down. | degraded | N-023 | |
| OS-09 | Charge: case empty | The case battery is empty, so a sensor in the case sees no charging power and looks "out of the case". A fallback (no motion for N min → storage) prevents it draining. | failure | N-039 | OQ-19 |
| OS-10 | Use: delete report | After a session a report (on-device algorithm results, internal memory only) is pending; the player clicks 5 times within 1 s to delete it. | normal | N-021 | |
| OS-11 | Maintain / service | A service engineer enables engineering serial mode with 3 long clicks on an engineering-configured unit; end-user units ignore the gesture. Field firmware update is not yet decided (see questions). | normal | N-022 | OQ-22 |
| OS-12 | Dispose | At end of life the sensor (with its Li-ion cell) is returned or disposed of under the battery and e-waste rules of the target markets. | normal | N-035 | target markets (new) |

## Life-cycle phases
| Phase | Scenarios | Key needs / open items |
|---|---|---|
| Manufacture | OS-01 | WLCSP assembly (G-04); assembler TBD (OQ-8) |
| Test | OS-01 | Pogo-pin pads UART + power + SWD (G-10); production test content and time not given |
| Ship / store | OS-02 | 6 months storage, then one full session (G-06); UN 38.3 |
| Use | OS-03, OS-04, OS-06, OS-07, OS-08, OS-10 | G-05, G-07, G-08, G-12 |
| Charge | OS-05, OS-09 | G-11 case contacts; charge time, temperature, empty-case fallback open |
| Maintain | OS-11 | Engineering serial mode (OQ-22); field firmware update not decided |
| Dispose | OS-12 | Market rules not given |

## Measures of effectiveness (MOE)
Only values the user gave are filled in; the rest are TBD and tied to the open question.

| MOE | Definition | Threshold | Objective |
|---|---|---|---|
| MOE-1 Session capture | Session length at 1000 samples/s per sensor (G-05) | 1.5 h at 1000 samples/s | TBD |
| MOE-2 Data completeness | % of samples of a 1.5 h session received by the app, at the range of OQ-5 | TBD (new question) | TBD |
| MOE-3 Shelf readiness | Full sessions available after storage from full charge (G-06) | 1 session of 1.5 h after 6 months | TBD |
| MOE-4 Sessions per charge | Full 1.5 h sessions from one full charge to the 3150 mV shutdown | TBD (OQ-13) | TBD |
| MOE-5 Production testability | Share of boards programmed and tested through the pogo-pin pads only | TBD (OQ-8) | TBD |
| MOE-6 Case readiness | Time to full charge of two sensors in the case | TBD (new question) | TBD |
| MOE-7 UX parity | uSensor HW V2.0 button gestures and BLE behaviours of G-12 reproduced, judged by the product owner | all G-12 gestures (click, 3 s hold, 5 clicks/1 s, 3x long-click) | TBD |

Engineering measures of performance derived from these (not stakeholder values, for system requirements):
total storage current <= 3 uA (G-06 note), cell PCM quiescent current < 1 uA (OQ-17).
