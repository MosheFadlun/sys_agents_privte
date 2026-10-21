# pnBoard — preliminary schematic: items to verify (2026-10-19)

The schematic (`05-design/schematic/pnboard.py` → `pnboard.kicad_sch`) was drafted at the user's request
**before** the spec and parts gates. This is the designer's own TO-VERIFY list, not an independent
review; `hw-schematic-review` still has to run on the frozen version.

Checks run: SKiDL ERC 0/0; `check_netlist.py` 53 components, 0 errors; KiCad ERC 1 error (W-1 below),
9 footprint-link warnings (placeholder footprints), 53 `lib_symbol_mismatch` (SKiDL symbol copies).

| ID | Sev | Block | Item | Source / evidence | Status |
|---|---|---|---|---|---|
| P-01 | blocker | mcu | Decoupling cap-to-pin assignment, FB1 position, DCC→L1→DECD for the CSP47. Values are from Nordic's CSP47 config 1 BOM; the wiring is our reading | nRF54L15 PS, "Circuit configuration 1 for CSP47" | open |
| P-02 | blocker | rf | Matching network copied from the QFN48 placeholder; CSP47 needs its own Nordic reference values and topology | nRF54L15 PS ref circuitry / DK files | open |
| P-03 | blocker | power | nPM1304: VBUS/VSYS/VBAT/VOUT1 cap values, BUCK1 inductor, VSET1 resistor for 1.8 V, unused BUCK2/CC1/CC2/VBUSOUT handling | nPM1304 PS reference circuit + VSET table | open |
| P-04 | major | power | NTC: fixed 10 k to GND assumes the cell has no thermistor and NTC is disabled in firmware. Li-ion charging without temperature sensing needs a decision | OQ-17, cell datasheet | open |
| P-05 | major | imu | ICM-42605 pin map from a third-party library; RESV pins left NC. Check pins and RESV handling in the TDK datasheet; also VDD/VDDIO cap values | TDK ICM-42605 datasheet | open |
| P-06 | major | ui | Button only on SHPHLD. Confirm the nPM1304 reports press/release fast enough (via GPIO0 interrupt) for clicks, 5 clicks/1 s and a 3 s long press; confirm its own long-press reset time > 3 s | OQ-21, nPM1304 PS | open |
| P-07 | major | imu | IMU powered from LOADSW1: when VDD_IMU is off, firmware must drive SPI/INT lines low or disconnect them (back-powering through ESD diodes) | design rule | open (firmware note) |
| P-08 | minor | ui | RGB LED pinout (1 = anode, 2/3/4 = R/G/B) from a third-party library; LED on nPM1304 on/off sinks pending OQ-20/OQ-24 | Würth 150044M155260 datasheet | open |
| P-09 | minor | power | nRF54L15 at VDD = 1.8 V with its DC/DC enabled: confirm the DC/DC's minimum input voltage, otherwise run the nRF in LDO mode or raise BUCK1 | nRF54L15 PS power chapter | open |
| P-10 | minor | all | Placeholder footprints `pnBoard:*_TBD`: nRF54L15 CSP47, nPM1304 CSP, ICM-42605 LGA-14, RGB LED 1010, 1612 crystal, button, cell tabs, charge pads | parts stage | open |
| W-1 | waiver | mcu | KiCad ERC: nRESET input not driven. Pulled up on-chip, driven by the debugger | — | accepted |

## Pin map used (nRF54L15 CSP47)
| Net | Pin | Ball | Peripheral |
|---|---|---|---|
| XL1 / XL2 | P1.00 / P1.01 | C5 / C6 | LFXO |
| IMU_SCK / MOSI / MISO / CS | P1.04 / P1.05 / P1.06 / P1.07 | D6 / E6 / D7 / E7 | SPIM21 |
| IMU_INT1 / INT2 | P1.09 / P1.10 | B3 / C3 | GPIO |
| PMIC_SCL / SDA | P1.11 / P1.12 | C4 / A3 | TWIM22 |
| PMIC_INT | P1.13 | B4 | GPIO (nPM1304 GPIO0) |
| UART_TX / RX | P1.14 / P1.15 | B5 / B6 | UARTE20 (production pads) |
| SWO | P2.07 | E4 | trace |
| SWDIO / SWDCLK / nRESET | — | F2 / E3 / D2 | debug |
