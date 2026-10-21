"""Generate lib/pnBoard.kicad_sym: custom symbols for pnBoard.

Pin tables and their sources:
- nRF54L15-CAAA (CSP47): nRF54L15 datasheet, "CSP47 (CAAA) package pin assignments".
  CSP47 has no balls B2 and C1.
- nPM1304 (CSP): nPM1304 datasheet, "Pin assignments", Table 2 (CSP ball assignments).
- ICM-42605 (LGA-14): from a third-party component library. **TO VERIFY** against the TDK
  datasheet pin table (incl. how to tie the RESV pins). Review item P-05.

Run: python make_pnboard_symbols.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[4] / "tools" / "kicad"))
from make_symbols import write_library  # noqa: E402

B, PI, PO, P, IN = "bidirectional", "power_in", "power_out", "passive", "input"

NRF54L15_CSP47 = [
    # left: supply, regulators, clocks, RF, debug, ground
    ("B7", "VDD", PI, "L"), ("G3", "VDD", PI, "L"),
    ("A7", "DCC", PO, "L"), ("A5", "DECD", P, "L"), ("A4", "DECA", P, "L"), ("B1", "DECRF", P, "L"),
    ("A1", "XC1", P, "L"), ("A2", "XC2", P, "L"),
    ("D1", "ANT", P, "L"),
    ("F2", "SWDIO", B, "L"), ("E3", "SWDCLK", IN, "L"), ("D2", "nRESET", IN, "L"),
    ("A6", "VSS", PI, "L"), ("G4", "VSS", PI, "L"), ("C2", "VSS_PA", PI, "L"),
    # right: GPIO
    ("C5", "P1.00/XL1", B, "R"), ("C6", "P1.01/XL2", B, "R"), ("C7", "P1.02/NFC1", B, "R"),
    ("D5", "P1.03/NFC2", B, "R"), ("D6", "P1.04/AIN0", B, "R"), ("E6", "P1.05/AIN1", B, "R"),
    ("D7", "P1.06/AIN2", B, "R"), ("E7", "P1.07/AIN3", B, "R"), ("F7", "P1.08/EXTREF", B, "R"),
    ("B3", "P1.09", B, "R"), ("C3", "P1.10", B, "R"), ("C4", "P1.11/AIN4", B, "R"),
    ("A3", "P1.12/AIN5", B, "R"), ("B4", "P1.13/AIN6", B, "R"), ("B5", "P1.14/AIN7", B, "R"),
    ("B6", "P1.15", B, "R"),
    ("G6", "P2.00", B, "R"), ("G7", "P2.01", B, "R"), ("F6", "P2.02", B, "R"), ("E5", "P2.03", B, "R"),
    ("F5", "P2.04", B, "R"), ("G5", "P2.05", B, "R"), ("F4", "P2.06", B, "R"), ("E4", "P2.07/SWO", B, "R"),
    ("D4", "P2.08", B, "R"), ("F3", "P2.09", B, "R"), ("G2", "P2.10", B, "R"),
    ("G1", "P0.00", B, "R"), ("F1", "P0.01", B, "R"), ("E2", "P0.02", B, "R"), ("E1", "P0.03", B, "R"),
    ("D3", "P0.04", B, "R"),
]

NPM1304_CSP = [
    ("B1", "VBUS", PI, "L"), ("B2", "VBUS", PI, "L"), ("C3", "VBUSOUT", PO, "L"),
    ("D5", "CC1", IN, "L"), ("B3", "CC2", IN, "L"),
    ("D1", "VBAT", P, "L"), ("D2", "VBAT", P, "L"), ("D3", "NTC", IN, "L"),
    ("C1", "VSYS", PO, "L"), ("C2", "VSYS", P, "L"),  # 2nd ball of the same rail: passive (one driver per net)
    ("D4", "SHPHLD", IN, "L"),
    ("A6", "AVSS", PI, "L"), ("A7", "PVSS1", PI, "L"), ("E7", "PVSS2", PI, "L"),
    ("C7", "PVDD", PI, "R"), ("B7", "SW1", PO, "R"), ("B6", "VOUT1", PI, "R"), ("E2", "VSET1", IN, "R"),
    ("D7", "SW2", PO, "R"), ("C6", "VOUT2", PI, "R"), ("E1", "VSET2", IN, "R"),
    ("B4", "LSIN1", PI, "R"), ("A4", "LSOUT1", PO, "R"), ("B5", "LSIN2", PI, "R"), ("A5", "LSOUT2", PO, "R"),
    ("A1", "LED0", P, "R"), ("A2", "LED1", P, "R"), ("A3", "LED2", P, "R"),
    ("E4", "VDDIO", PI, "R"), ("E5", "SDA", B, "R"), ("E3", "SCL", IN, "R"),
    ("D6", "GPIO0", B, "R"), ("E6", "GPIO1", B, "R"), ("C5", "GPIO2", B, "R"), ("C4", "GPIO3", B, "R"),
]

ICM42605_LGA14 = [  # TO VERIFY (P-05)
    (8, "VDD", PI, "L"), (5, "VDDIO", PI, "L"), (6, "GND", PI, "L"),
    (2, "RESV", P, "L"), (3, "RESV", P, "L"), (7, "RESV", P, "L"), (10, "RESV", P, "L"), (11, "RESV", P, "L"),
    (12, "AP_CS", IN, "R"), (13, "AP_SCL/SCLK", IN, "R"), (14, "AP_SDA/SDIO/SDI", B, "R"),
    (1, "AP_SDO/AD0", B, "R"), (4, "INT1", "output", "R"), (9, "INT2/FSYNC", B, "R"),
]

if __name__ == "__main__":
    out = write_library(HERE / "pnBoard.kicad_sym", {
        "nRF54L15-CAAA": {"pins": NRF54L15_CSP47, "footprint": "pnBoard:nRF54L15_CSP47_TBD",
                          "datasheet": "https://docs.nordicsemi.com/bundle/ps_nrf54l15/"},
        "nPM1304-CSP": {"pins": NPM1304_CSP, "footprint": "pnBoard:nPM1304_CSP35_TBD",
                        "datasheet": "https://docs.nordicsemi.com/bundle/ps_npm1304/"},
        "ICM-42605": {"pins": ICM42605_LGA14, "footprint": "pnBoard:LGA-14_2.5x3mm_TBD",
                      "datasheet": "https://invensense.tdk.com/products/motion-tracking/6-axis/icm-42605/"},
    })
    print("wrote", out)
