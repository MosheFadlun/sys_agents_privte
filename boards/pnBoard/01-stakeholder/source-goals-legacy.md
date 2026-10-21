# pnBoard — goals (human-owned)

> Interview in progress. G-01 to G-03 are decided. Everything marked _TBD_ is an open question in STATUS.md.

## Purpose
_TBD (OQ-1)_: what it is, who uses it, what problem it solves.

## Must-have functions
- **G-05: Record IMU sessions of 1.5 h at 1000 samples/s.**
- **G-08: No external flash** (user, 2026-10-18): raw data is streamed live over BLE. Only small
  results/buffers are kept in the nRF54L15's internal memory.
- **G-07: Some of the algorithms shall run on the device** (user, 2026-10-18). Which ones: OQ-16.
- Other functions: _TBD (OQ-2)_.

Engineering consequences of G-07 (to check in the spec stage):
- Compute: the nRF54L15 has an Arm Cortex-M33 (128 MHz, FPU) plus a RISC-V coprocessor, about 256 KB
  RAM and 1.5 MB non-volatile memory (verify in the datasheet). At 1000 sps the algorithm gets ~1 ms
  per sample, about 128k CPU cycles, minus BLE/flash work. Fine for filters, fusion and event
  detection; small ML models need profiling.
- Energy: CPU time during the session adds to the 6–12 mAh session budget (G-06).
- If the device sends **results instead of raw data**, the 65 MB per session (G-05) shrinks a lot,
  and with it the external flash and the upload time. This is the biggest lever in the design.

Engineering consequences of G-05 (rough numbers; the spec stage computes them properly):
- Data rate, 6-axis × 16 bit = 12 B/sample → **12 kB/s (96 kbit/s)** before timestamps/packet overhead.
- One session = 12 kB/s × 5400 s ≈ **65 MB**. With no external flash (G-08) and 1.5 MB internal
  memory, raw data cannot be stored for later upload: it must be streamed, or reduced on the device (G-07).
- Streaming 96 kbit/s over BLE is feasible (2M PHY, data length extension), but the phone/gateway
  must keep the link up for 1.5 h, and data lost on a dropout must be buffered or accepted.
- With gyro + accel at 1 kHz, plus BLE or flash writes, the session current is in the mA range,
  so a 45 mAh cell gives a limited number of sessions per charge (OQ-4, OQ-13).

## Interfaces & connectors
- **G-10: UART TX/RX shall be available for debugging on the production line** (test pads, with power and SWD, for a pogo-pin fixture).
Charging contacts to the case (G-11).

## Power
- **G-01: The device shall use a lithium-ion (Li-ion / LiPo) battery of 45 mAh.**
- **G-06: After 6 months in standby, the battery shall still hold enough charge for one full
  1.5 h session** (user, 2026-10-18; this defines "very low power").
  Rough budget (spec stage to redo it with datasheet numbers):
  45 mAh × 80–90% usable − Li-ion self-discharge 1–3 %/month × 6 − one session 6–12 mAh
  (IMU at 1 kHz + BLE or flash, plus the offload) leaves **≈ 3.6–7 µA average standby**.
  Design target: **total standby ≤ 3 µA**, all parts included (protection IC, regulator, IMU,
  flash, MCU, leakage).
  Consequences:
  - Every always-powered part needs a sleep current well under 1 µA, or must be switched off
    with a load switch (likely the IMU and the external flash).
  - The cell's protection IC and the regulator need sub-µA quiescent current.
  - BLE advertising in standby is too expensive (≈ 7 µA at a 2 s interval in the sponge-tag
    analysis), so the device needs another way to wake up (OQ-15).
- Charging: by the case, through contacts (VBUS + GND) (G-11).

Engineering consequences of G-01 (for the spec stage to analyse, not decisions yet):
- A Li-ion cell runs from 4.2 V full to about 3.0 V empty, 3.7 V nominal. That is **above the nRF54L15
  VDD maximum (3.6 V)**, so a regulator (LDO or buck) is needed between the cell and the MCU,
  and its quiescent current counts against the battery life.
- A rechargeable cell needs an on-board charger IC, and protection against over-discharge,
  over-charge and short circuit (often built into the cell's protection PCM). Confirm which.
- 45 mAh is small (typical cell around 20 × 12 × 4 mm). Charge current about 0.5–1 C = 22–45 mA.

## MCU
- **G-03: The MCU shall be the Nordic nRF54L15.**
- **G-04: Package: WLCSP** (user, 2026-10-18). Consequence: fine-pitch BGA-style land pattern, likely
  via-in-pad / HDI PCB and X-ray inspection at assembly; check the assembly house supports it (OQ-8).
- The nRF54L15 is supported by the installed nRF Connect SDK v2.9.3 (nrf54l15dk board present).
  The sponge-tag example already has its QFN48 pin table, KiCad symbol and part of Nordic's reference circuit.

## User interface (UX/UI)
- **G-12: The UX/UI shall work like the current uSensor, hardware V2.0 variant** (user, 2026-10-18).
  Source: `SoftwareDev/pm_firmware/docs/UI_UX_REQUIREMENTS.md` (full spec, REQ-LED/BTN/BATT/BLE/PWR) and
  `UI_UX_README.md` (quick reference).
  - One RGB status LED, one button. **No display, buzzer or vibration motor.**
  - **LED colors and blink patterns: the user will define new ones for pnBoard** (2026-10-18). The uSensor
    table below is reference only, not a requirement (OQ-24).
  - LED idle pattern = battery band (Low < 20 %, Mid 20–34 %, Full ≥ 35 %) × charging state, or the
    session state (blue single flash = logging, white pulse = report pending, red/green flicker =
    not configured). V2.0: no LED in Mid/Full when not charging.
  - Button click → one-shot battery-level pulse (R / R+G / R+G+B), then back to idle. Long press
    **3 s** → shut down and end the session. 5 clicks in 1 s with a report pending → delete the report.
    3× long-click → engineering serial mode (engineering units only).
  - The button is the only way to power on from full power-off (REQ-BTN-2, REQ-PWR-3).
  - Shutdown: dim red+green fade, then off. Auto shutdown at VBAT ≤ 3150 mV unless charging.
  - BLE: name `Soccer<last 2 MAC bytes>`, no pairing; advertising while on and not connected.

Engineering consequences of G-12 (for the spec/schematic stages):
- **LED dimming (risk):** the uSensor uses PWM levels (20 % steady, amber = red 15 % + green 5 %).
  The nPM1304 LED sinks look like **on/off only** (to verify in the datasheet, OQ-20). If so, either
  drive the LED from nRF54L15 PWM through 3 small N-MOSFETs (the anode is on VSYS up to 4.2 V,
  higher than the 1.8 V GPIOs, so the GPIOs cannot sink it directly), or change those states to
  blink-only patterns.
- **LED power:** steady 20 % LED while charging is fine (case power). On battery, keep only
  short flashes, plus ~100 µA per enabled nPM1304 LED driver while it is on (see selection.md).
- **DFU bootloader LED** (REQ-LED-5) uses direct GPIO on the uSensor. With the LED on the nPM1304,
  the bootloader would need I2C to the PMIC. nRF PWM driving avoids this.
- **Button:** SW1 must reach both the nPM1304 SHPHLD pin (wake from ship mode = "full power-off")
  and an nRF54L15 GPIO (clicks, long press). The nPM1304's own long-press reset time must be
  longer than the 3 s shutdown gesture (OQ-21).
- **Engineering serial mode:** the uSensor enables USB CDC. pnBoard has no USB, so this maps to the
  UART test pads (G-10), which are not reachable inside a closed enclosure (OQ-22).
- **Continuous 500 ms advertising** while on costs tens of µA. It only fits G-06 if "standby"
  means ship mode/off and the device is on only around sessions (OQ-23).
- The open uSensor UX items (BLE-connected LED, wake from shipping mode) are partly answered on
  pnBoard: case power (VBUS) or the button wakes it.

## Wireless / RF
_TBD (OQ-5)_: BLE? range?

## Sensors & peripherals
- **G-02: The device shall include a TDK InvenSense ICM-42605 IMU** (6-axis accelerometer + gyroscope).
- Other sensors/peripherals: _TBD (OQ-2)_.

Engineering consequences of G-02 (for the spec/parts stages to check):
- Interface: the ICM-42605 supports I2C, I3C and SPI. Choose by data rate (OQ-10).
- Supply: runs from the regulated rail (not straight from the Li-ion cell), and the I/O level must
  match the nRF54L15 GPIO voltage.
- Its interrupt pins (INT1/INT2) should go to nRF GPIOs, so the MCU can sleep until motion or data-ready.
- Gyro current is in the mA range and dominates the budget on a 45 mAh cell, so the sample rate and
  how often the gyro is on drive the battery life (OQ-4, OQ-10).
- The parts stage must check its lifecycle and stock, and name a pin-compatible alternate.

## Mechanical
- **G-11: Each case holds two sensors. A sensor inside the case shall not operate** (stays in its lowest-power state) and wakes when taken out.
  **The case charges the sensors through contacts** (user, 2026-10-18), so in the case = charging power (VBUS) present;
  the nPM1304 detects it and firmware stops operating. No magnet needed.
_TBD (OQ-6)_: max board size, enclosure, connector/button positions.

## Environment
_TBD (OQ-7)_: temperature (Li-ion: charging typically only 0–45 °C), IP rating, drops, ESD.

## Production
_TBD (OQ-8)_: quantity, target BOM cost, fab/assembly house, deadline.

## What "done" looks like on the bench
_TBD (OQ-9)_

## Out of scope
_TBD_
