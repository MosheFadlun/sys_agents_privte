"""pnBoard schematic, circuit-as-code (SKiDL 3).   *** PRELIMINARY DRAFT ***

Drafted 2026-10-19 at the user's request BEFORE the spec and parts gates. It follows the
preliminary BOM (05-design/parts/) and the goals G-01..G-12. Everything marked TO VERIFY / TBD is listed in
08-verification/design-reviews/schematic.md and must be resolved before the schematic can be frozen.

Run:  python pnboard.py   -> pnboard.net + pnboard.kicad_sch + pnboard.erc
Then: python ../../../../tools/kicad/check_netlist.py pnboard.net
      python ../../../../tools/kicad/kicad_checks.py erc pnboard.kicad_sch
"""
import builtins
import os
from pathlib import Path

os.environ.setdefault("KICAD10_SYMBOL_DIR", r"C:\Program Files\KiCad\10.0\share\kicad\symbols")
os.environ.setdefault("KICAD10_FOOTPRINT_DIR", r"C:\Program Files\KiCad\10.0\share\kicad\footprints")

import skidl
from skidl import (KICAD10, POWER, ERC, Net, Part, Pin, generate_netlist, generate_schematic,
                   lib_search_paths, set_default_tool)

NC = builtins.NC
set_default_tool(KICAD10)
HERE = Path(__file__).parent
lib_search_paths[KICAD10].append(str(HERE / "lib"))

_default_fp_handler = skidl.empty_footprint_handler
skidl.empty_footprint_handler = lambda part: None if part.ref.startswith("#") else _default_fp_handler(part)


def P(lib, name, value=None, footprint=None):
    part = Part(lib, name, footprint=footprint)
    if value is not None:
        part.value = value
    return part


C = lambda v, fp="Capacitor_SMD:C_0201_0603Metric": P("Device", "C", v, fp)
R = lambda v, fp="Resistor_SMD:R_0201_0603Metric": P("Device", "R", v, fp)
L = lambda v, fp="Inductor_SMD:L_0201_0603Metric": P("Device", "L", v, fp)

# --- Nets --------------------------------------------------------------------------------------
gnd = Net("GND")
vbus = Net("VBUS")          # from the case charging contacts (G-11)
vbat = Net("VBAT")          # Li-ion cell, 3.0-4.2 V (G-01)
vsys = Net("VSYS")          # nPM1304 system rail (VBUS or VBAT)
v1v8 = Net("VDD_1V8")       # nPM1304 BUCK1: nRF54L15, nPM VDDIO, I/O level of everything
vdd_nrf = Net("VDD_NRF")    # after FB1 (Nordic ref)
vdd_imu = Net("VDD_IMU")    # nPM1304 LOADSW1 output: IMU off in standby (G-06)
for _n in (gnd, vbus, vbat, vsys, v1v8, vdd_nrf, vdd_imu):
    _n.drive = POWER

pmic_sda, pmic_scl, pmic_int = Net("PMIC_SDA"), Net("PMIC_SCL"), Net("PMIC_INT")
imu_sck, imu_mosi, imu_miso, imu_cs = Net("IMU_SCK"), Net("IMU_MOSI"), Net("IMU_MISO"), Net("IMU_CS")
imu_int1, imu_int2 = Net("IMU_INT1"), Net("IMU_INT2")
uart_tx, uart_rx = Net("UART_TX"), Net("UART_RX")
swdio, swdclk, nreset, swo = Net("SWDIO"), Net("SWDCLK"), Net("NRESET"), Net("SWO")
btn = Net("BTN_SHPHLD")


def power():
    """Charging contacts -> nPM1304 -> VSYS -> BUCK1 1.8 V; load switch for the IMU.

    G-09 nPM1304, G-11 case contacts. Capacitor values are typical placeholders: TO VERIFY
    against the nPM1304 reference circuit (P-03).
    """
    # J1: charging contacts (2 gold pads), ESD on VBUS
    for net, name in ((vbus, "VBUS"), (gnd, "GND")):
        P("Connector", "TestPoint", f"CASE_{name}", "pnBoard:ChargePad_TBD")[1] += net
    P("Device", "D_TVS", "ESD VBUS (TBD)", "Diode_SMD:D_SOD-882")[1, 2] += vbus, gnd

    # Li-ion cell with PCM (OQ-17)
    bt = P("Device", "Battery_Cell", "LiPo 45mAh", "pnBoard:LiPo_tabs_TBD")
    bt["+"] += vbat
    bt["-"] += gnd

    u = P("pnBoard", "nPM1304-CSP", None, "pnBoard:nPM1304_CSP35_TBD")
    u["VBUS"] += vbus
    u["VBAT"] += vbat
    u["VSYS", "PVDD"] += vsys
    u["AVSS", "PVSS1", "PVSS2"] += gnd
    u["VBUSOUT"] += NC                       # not used (no USB host)
    u["CC1", "CC2"] += NC                    # no USB-C; TO VERIFY unused-CC handling (P-03)
    C("1uF", "Capacitor_SMD:C_0402_1005Metric")[1, 2] += vbus, gnd      # TO VERIFY
    C("10uF", "Capacitor_SMD:C_0402_1005Metric")[1, 2] += vsys, gnd     # TO VERIFY
    C("4.7uF", "Capacitor_SMD:C_0402_1005Metric")[1, 2] += vbat, gnd    # TO VERIFY

    # NTC: cell thermistor if the cell has one, else a fixed 10k and NTC disabled in firmware (P-04)
    ntc = Net("NTC")
    u["NTC"] += ntc
    R("10k")[1, 2] += ntc, gnd

    # BUCK1 -> 1.8 V (UART/IO level 1.8 V, G-10)
    sw1 = Net("BUCK1_SW")
    u["SW1"] += sw1
    L("2.2uH (TBD)", "Inductor_SMD:L_0603_1608Metric")[1, 2] += sw1, v1v8
    u["VOUT1"] += v1v8
    C("10uF", "Capacitor_SMD:C_0402_1005Metric")[1, 2] += v1v8, gnd
    vset1 = Net("VSET1")
    u["VSET1"] += vset1
    R("TBD (1.8V)")[1, 2] += vset1, gnd      # value from the nPM1304 VSET table (P-03)

    # BUCK2 unused: TO VERIFY recommended handling of SW2/VOUT2/VSET2 when unused (P-03)
    u["SW2", "VOUT2"] += NC
    u["VSET2"] += gnd

    # LOADSW1: VDD_1V8 -> VDD_IMU (IMU off in standby, G-06); LOADSW2 unused
    u["LSIN1"] += v1v8
    u["LSOUT1"] += vdd_imu
    C("1uF")[1, 2] += vdd_imu, gnd
    u["LSIN2", "LSOUT2"] += NC

    # Host interface (1.8 V)
    u["VDDIO"] += v1v8
    C("100nF")[1, 2] += v1v8, gnd
    u["SDA"] += pmic_sda
    u["SCL"] += pmic_scl
    R("4.7k")[1, 2] += v1v8, pmic_sda
    R("4.7k")[1, 2] += v1v8, pmic_scl
    u["GPIO0"] += pmic_int                   # interrupt to the nRF: VBUS in/out, button, charger
    u["GPIO1", "GPIO2", "GPIO3"] += NC

    # Button (G-12): to SHPHLD only. SHPHLD sits at battery level, so it must NOT go to an nRF
    # 1.8 V GPIO; the nRF learns about presses via the nPM1304 interrupt (P-06, OQ-21).
    u["SHPHLD"] += btn
    P("Switch", "SW_Push", "SW (TBD)", "pnBoard:Button_TBD")[1, 2] += btn, gnd

    # RGB status LED (G-12, D2): common anode on VSYS, cathodes on the nPM1304 LED sinks.
    # On/off only (OQ-20); the user will define colors/patterns (OQ-24).
    led = P("Device", "LED_ARGB", "150044M155260", "pnBoard:LED_RGB_1010_TBD")
    led["A"] += vsys
    led["RK"] += Net("LED_R")
    led["GK"] += Net("LED_G")
    led["BK"] += Net("LED_B")
    u["LED0"] += led["RK"].net
    u["LED1"] += led["GK"].net
    u["LED2"] += led["BK"].net

    # KiCad ERC: rails fed through passive parts (contacts, cell, inductor, ferrite) need a flag.
    # VSYS and VDD_IMU are driven by nPM1304 power-output pins already.
    for net in (vbus, vbat, v1v8, vdd_nrf, gnd):
        Part("power", "PWR_FLAG")[1] += net


def mcu():
    """nRF54L15 CSP47 with Nordic circuit configuration 1 (DC/DC on, NFC off).

    Values from Nordic's CSP47 config 1 BOM (L1 4.7 uH 0402, X2 32 MHz 1612, X1 32.768 kHz 2012,
    C1/C2 2.2 uF, C8 100 nF, C10 10 uF, C11 100 nF optional, C12 10 nF, FB1). The cap-to-pin
    assignment and FB1 position are our reading of the reference (P-01), as in sponge-tag.
    """
    u = P("pnBoard", "nRF54L15-CAAA", None, "pnBoard:nRF54L15_CSP47_TBD")
    P("Device", "FerriteBead_Small", "FB", "Inductor_SMD:L_0201_0603Metric")[1, 2] += v1v8, vdd_nrf
    u["VDD"] += vdd_nrf
    u["VSS", "VSS_PA"] += gnd
    C("10uF", "Capacitor_SMD:C_0402_1005Metric")[1, 2] += vdd_nrf, gnd   # C10
    C("2.2uF")[1, 2] += vdd_nrf, gnd                                    # C1
    C("100nF")[1, 2] += vdd_nrf, gnd                                    # C8

    dcc, decd, deca = Net("DCC"), Net("DECD"), Net("DECA")
    u["DCC"] += dcc
    L("4.7uH", "Inductor_SMD:L_0402_1005Metric")[1, 2] += dcc, decd      # L1
    u["DECD"] += decd
    C("2.2uF")[1, 2] += decd, gnd                                       # C2
    u["DECA", "DECRF"] += deca
    C("100nF")[1, 2] += deca, gnd                                       # C11 (optional)
    C("10nF")[1, 2] += deca, gnd                                        # C12

    xc1, xc2, xl1, xl2 = Net("XC1"), Net("XC2"), Net("XL1"), Net("XL2")
    x2 = P("Device", "Crystal_GND24", "32MHz", "pnBoard:Crystal_1612_TBD")
    x2[1, 3] += xc1, xc2
    x2[2, 4] += gnd
    u["XC1"] += xc1
    u["XC2"] += xc2
    P("Device", "Crystal", "32.768kHz", "Crystal:Crystal_SMD_2012-2Pin_2.0x1.2mm")[1, 2] += xl1, xl2
    u["P1.00/XL1"] += xl1
    u["P1.01/XL2"] += xl2

    # RF: same unverified placeholder topology as sponge-tag; the CSP47 matching network may
    # differ from QFN48 (P-02, blocker)
    ant_pin, rf1, rf2, rf50 = Net("RF_ANT_PIN"), Net("RF1"), Net("RF2"), Net("RF_50R")
    u["ANT"] += ant_pin
    L("2.7nH")[1, 2] += ant_pin, rf1
    C("1.5pF")[1, 2] += rf1, gnd
    L("3.5nH")[1, 2] += rf1, rf2
    C("2.0pF")[1, 2] += rf2, gnd
    L("3.5nH")[1, 2] += rf2, rf50
    rf_ant = Net("RF_ANT")
    C("DNP", "Capacitor_SMD:C_0201_0603Metric")[1, 2] += rf50, gnd
    R("0R")[1, 2] += rf50, rf_ant
    C("DNP", "Capacitor_SMD:C_0201_0603Metric")[1, 2] += rf_ant, gnd
    ant = P("Device", "Antenna_Chip", "2450AT18A100E", "RF_Antenna:Johanson_2450AT18x100")
    ant["FEED"] += rf_ant
    ant["PCB_Trace"] += NC

    # Pin map (all serial peripherals on port P1; instance 20 = UART, 21 = SPIM, 22 = TWIM)
    pin_map = {
        "P1.04/AIN0": imu_sck,      # SPIM21 SCK (clock-capable pin)
        "P1.05/AIN1": imu_mosi,
        "P1.06/AIN2": imu_miso,
        "P1.07/AIN3": imu_cs,
        "P1.09": imu_int1,
        "P1.10": imu_int2,
        "P1.11/AIN4": pmic_scl,     # TWIM22 SCL (clock-capable pin)
        "P1.12/AIN5": pmic_sda,
        "P1.13/AIN6": pmic_int,
        "P1.14/AIN7": uart_tx,      # UARTE20, production pads (G-10)
        "P1.15": uart_rx,
        "SWDIO": swdio,
        "SWDCLK": swdclk,
        "nRESET": nreset,
        "P2.07/SWO": swo,
    }
    for pin, net in pin_map.items():
        u[pin] += net

    for pin in u.pins:
        if pin.is_connected():
            continue
        if pin.func != Pin.types.BIDIR:
            raise SystemExit(f"U nRF pin {pin.num} ({pin.name}) is not connected and is not a GPIO")
        pin += NC


def imu():
    """ICM-42605 on SPI (G-02, G-05: 1 kHz x 12 B, SPI chosen over I2C for headroom; OQ-10).

    Powered from the load switch (VDD_IMU) so it is fully off in standby. Firmware must drive the
    SPI lines low / disconnect them while VDD_IMU is off to avoid back-powering (P-07).
    Pin map TO VERIFY (P-05).
    """
    u = P("pnBoard", "ICM-42605", None, "pnBoard:LGA-14_2.5x3mm_TBD")
    u["VDD", "VDDIO"] += vdd_imu
    u["GND"] += gnd
    C("100nF")[1, 2] += vdd_imu, gnd    # VDD   (value TO VERIFY)
    C("100nF")[1, 2] += vdd_imu, gnd    # VDDIO (value TO VERIFY)
    u["AP_CS"] += imu_cs
    u["AP_SCL/SCLK"] += imu_sck
    u["AP_SDA/SDIO/SDI"] += imu_mosi
    u["AP_SDO/AD0"] += imu_miso
    u["INT1"] += imu_int1
    u["INT2/FSYNC"] += imu_int2
    u["RESV"] += NC                      # TO VERIFY: NC or GND per datasheet (P-05)


def debug():
    """SWD (Tag-Connect TC2030-NL) + production pads (G-10)."""
    j = P("Connector", "Conn_ARM_SWD_TagConnect_TC2030-NL", None,
          "Connector:Tag-Connect_TC2030-IDC-NL_2x03_P1.27mm_Vertical")
    j["VCC"] += v1v8
    j["GND"] += gnd
    j["SWDIO"] += swdio
    j["SWCLK"] += swdclk
    j["~{RESET}"] += nreset
    j["SWO"] += swo
    # 6 production pads (UART at 1.8 V)
    for net in (uart_tx, uart_rx, v1v8, gnd, vbat, vbus):
        P("Connector", "TestPoint", f"TP_{net.name}", "TestPoint:TestPoint_Pad_D1.0mm")[1] += net


def main():
    power()
    mcu()
    imu()
    debug()
    ERC()
    generate_netlist(file_=str(HERE / "pnboard.net"))
    generate_schematic(filepath=str(HERE), top_name="pnboard", title="pnBoard (PRELIMINARY)", mode="labels")


if __name__ == "__main__":
    main()
