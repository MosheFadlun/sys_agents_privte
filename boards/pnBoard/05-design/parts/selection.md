# pnBoard — component selection (PRELIMINARY)

> Done before the spec stage at the user's request (2026-10-18). Assumptions are listed below;
> stock/price columns are NOT CHECKED. The parts gate cannot be approved until the spec exists
> and every TBD/UNVERIFIED item is resolved.

## Architecture
```
 case contacts VBUS/GND ── ESD ── nPM1304 ── charger 4-100 mA ── Li-ion 45 mAh (with PCM)
                                            ├─ BUCK1 1.8 V ──── nRF54L15 WLCSP (BLE, algorithms)
                                            ├─ LSW1 (load switch from BUCK1) ── ICM-42605 IMU (off in standby)
                                            ├─ fuel gauge (V/I/T read by nRF over I2C, algorithm in NCS)
                                            └─ I2C ── nRF54L15
 button ── nPM1304 SHPHLD (wake from ship mode) / nRF GPIO
 VBUS present (in the case) ── nPM1304 VBUS detect → nRF: stop session, charge
 UART_TX/RX + SWD + VDD/GND/VBAT/VBUS pads ── production fixture (1.8 V logic)
```

## Assumptions made for open questions
| OQ | Assumed | Why | Changes if wrong |
|---|---|---|---|
| OQ-12 storage | **Decided: no external flash** (user, 2026-10-18). Raw data is streamed live over BLE; only small results/buffers fit in the nRF54L15's 1.5 MB internal memory | — | A 1.5 h raw session (65 MB) cannot be stored on the device; a BLE dropout loses raw data unless the on-device algorithms reduce it (G-07) |
| OQ-15 wake | Button; standby = nPM1304 ship mode (or hibernate, which adds a wake-up timer) | Sub-µA standby with everything off (value to verify); the cheapest way to meet G-06 | Motion wake needs the IMU powered in standby (µA) |
| OQ-3 charging | **Decided: charged by the case through contacts** (VBUS + GND) | nPM1304 input regulator is USB-C compatible (4.0–5.5 V, 22 V transient protection) | — |
| Rail | 1.8 V from nPM1304 BUCK1; the IMU through the nPM1304 load switch | All parts run at 1.8 V; lowest power | BUCK2 is free if a second voltage is needed |

## Why these parts
| Part | Why | Goal |
|---|---|---|
| NRF54L15-CAAA-R | The WLCSP ordering code of the chosen MCU. Distributors list it; about 2.45 × 2.25 mm. Very fine ball pitch → HDI PCB (via-in-pad) and X-ray at assembly | G-03, G-04 |
| ICM-42605 | Chosen by the user. **Lifecycle not confirmed**: the only datasheet found is an old 2020 revision, and the candidate replacement ICM-42688-P has the same 2.5 × 3 mm LGA-14 package but pin and firmware compatibility are unconfirmed | G-02 |
| nPM1304 | Chosen by the user (2026-10-18). Nordic PMIC for small batteries: charger **4–100 mA** (this cell: 22–45 mA), JEITA, termination 3.5–4.65 V; 2 bucks 1.0–3.3 V / 200 mA; 2 load switches (100 mA) or LDOs (50 mA), one of which powers the IMU, **so no separate load switch**; ship and hibernate modes; **fuel gauge** (runs on the nRF in NCS), so the device can check before a session that the charge is enough (G-06); watchdog, button hard-reset, power-loss warning. Configured over I2C by firmware. Replaces nPM1100 + TPS22916C | G-01, G-06 |
| Würth 150044M155260 RGB LED | User choice (2026-10-18). 1.0 × 1.0 mm diffused RGB. Green/blue Vf ≈ 2.7–2.8 V, so it cannot run from the 1.8 V rail: anode to VSYS/VBAT, cathodes on the three nPM1304 LED sinks. **Power rules:** each enabled nPM1304 LED driver draws ~100 µA even with the LED off, so firmware enables it only for the blink; average LED current = I × duty, e.g. 5 mA × 10 ms / 5 s = 10 µA. Check the pinout is common anode, and the LED-sink current setting, in the datasheets | — |
| Case detection = VBUS | G-11 decided (user, 2026-10-18): **the case charges the sensors through contacts**, so in the case = VBUS present. The nPM1304 reports VBUS to the nRF: firmware stops any session and charges. While in the case the sensor runs from VBUS, not the battery. VBUS connected also wakes the nPM1304 from ship mode (true for the nPM1300 family; verify in the nPM1304 datasheet). No magnet or magnetic switch needed | G-06, G-11 |
| UART test pads | G-10: production debug/test over UART (TX, RX) plus VDD, GND, VBAT, VBUS, in one pogo-pin cluster with the SWD pads. 1.8 V logic, so the fixture's USB-UART adapter must be set to 1.8 V | G-10 |
| Chip antenna | Small; a PCB antenna is an option if the board is long enough | — |

## Standby budget check (target ≤ 3 µA, G-06)
| Item | Current | Source |
|---|---|---|
| nPM1304 in ship mode | **TO VERIFY** (sub-µA expected; the related nPM1300 is 370 nA) | nPM1304 datasheet |
| Battery PCM (protection IC) | **unknown**, often a few µA | OQ-17: must pick a cell whose PCM is < 1 µA |
| Load switch leakage, capacitor leakage | tens of nA | estimate |
| nRF54L15, IMU | 0 (unpowered in ship mode) | by design |
| **Total** | **< 1 µA + PCM** (if the nPM1304 ship-mode figure confirms) | fits the 3 µA target if the PCM is low-Iq |

## Still to resolve before the parts gate
- Case with an empty battery: no VBUS, so a sensor in the case looks "out of the case". Firmware fallback: no motion for N minutes → ship mode (OQ-19).
- Charging contacts: pad size/plating, case spring-pin force, ESD part for exposed contacts.
- RGB LED: confirm common anode and Vf in the Würth datasheet; blue at end of charge (VBAT ≈ 3.0 V) leaves little headroom over Vf; nPM1304 LED sink current per channel.
- nPM1304: ship/hibernate current, exact ordering code, fuel-gauge accuracy for a 45 mAh cell, NCS version support: the installed NCS v2.9.3 has nPM1300 drivers but no nPM1304, so the firmware needs a newer NCS (human approval to upgrade).
- ICM-42605 lifecycle (or switch to an active alternative), with a pin-by-pin comparison.
- nRF54L15 WLCSP ball pitch and land pattern; Nordic's WLCSP reference circuit values.
- Battery supplier and PCM quiescent current (OQ-17); cell size vs mechanics (OQ-6).
- Streaming throughput and dropout handling at 96 kbit/s (spec stage); buffer size in internal RAM.
- Crystals, inductors, button, LED, connector MPNs; stock checks at DigiKey/Mouser/LCSC.
