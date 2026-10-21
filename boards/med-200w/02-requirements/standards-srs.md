# med-200w: system requirements specification, phase 1 (standards-derived)

Process: system requirements definition (ISO/IEC/IEEE 15288 §6.4.3), agent `se-requirements`.
Status: **draft**, not baselined. Machine-readable source: `system-requirements.csv` (SyR-001 to SyR-190).
Date: 2026-10-21.

## 1 Scope

Phase 1 holds only the system-level requirements imposed by the applicable standards and regulations,
stated at the system boundary. It does not include:
- stakeholder or functional requirements beyond what a standard imposes (there are no stakeholder needs yet);
- board, element or design requirements (phase 2, after architecture).

**Traceability in this phase.** With no StR yet, each SyR's `parent` is the standard clause that
imposes it, written as one token with no spaces: `<standard>:<edition>§<clause>`, for example
`IEC60601-1:2005+A2:2020§8.7.3`. Multiple parents are separated by `;`. When StRs exist (se-stakeholder),
each SyR will also get its StR parent. The clause stays in the rationale.

**Value certainty.** No purchased standard text was available. Values marked **[TBD-verify]** in the
requirement text, or "TBD-verify" in the rationale, come from memory or a secondary source. They
must be checked against the purchased edition before SRR (OQ-22). Values marked **TBD** are product decisions.

Abbreviations: NC = normal condition, SFC = single fault condition, MOPP/MOOP = means of patient/operator
protection, AP = applied part, RMF = risk management file, IFU = instructions for use, EP = essential performance,
UT = rated a.c. mains voltage.

## 2 Product facts and assumptions

Facts from the user: medical device; regulatory Class II; mains powered 110/220 V (designed for
100-240 V, 50/60 Hz); secondary rechargeable battery; overall power 200 W; home healthcare use only;
skin-contact electrodes measuring ECG, bio-impedance and temperature (intact skin, non-invasive, no
direct cardiac application).

| # | Assumption | Affects | OQ |
|---|---|---|---|
| A-1 | Regulatory class = FDA Class II (510(k)) and EU MDR Class IIa (Rule 10, monitoring of physiological parameters) | NB involvement, CE+NB number (SyR-176) | OQ-2 |
| A-2 | Electrical protection = Class II (double/reinforced insulation, no protective earth), also internally powered because of the battery | SyR-001, insulation SyR-038..047, leakage (no earth leakage), surge (no line-earth), SyR-164 | OQ-1 |
| A-3 | Markets: USA (FDA, ANSI/AAMI ES60601-1, FDA-recognized consensus standards) and EU (MDR, EN harmonized standards) | whole document | OQ-22 |
| A-4 | Use environment: home healthcare only (IEC 60601-1-11); lay operator (patient or caregiver) | EMC home levels, IP21, environment, usability, paper IFU | (user decision) |
| A-5 | Applied part: one defibrillation-proof type CF applied part covering ECG, bio-impedance and temperature electrodes | SyR-002, SyR-019..037, 040, 050..052, 165 | OQ-3 |
| A-6 | Mains: 100-240 V, 50/60 Hz, overvoltage category II, pollution degree 2, material group IIIb | SyR-009, 010, creepage/clearance | n/a |
| A-7 | Battery chemistry: Li-ion (TBD) | SyR-081..093 | OQ-8 |
| A-8 | Particular standard: IEC 60601-2-27 (ECG monitoring) used as the ECG baseline, even though its scope excludes home-use monitors (it says to apply its relevant clauses) | SyR-113..126, alarms | OQ-4 |
| A-9 | No radio and no network connection until confirmed (conditional SyR written) | SyR-112, 156..159 | OQ-9 |
| A-10 | Continuous operation; alarm system present (IEC 60601-2-27 monitoring implies physiological and technical alarms) | SyR-003, 141..147 | OQ-5, OQ-23 |
| A-11 | 200 W is the rated mains input power | SyR-012, 013, 096 (IEC 61000-3-2 limits apply above 75 W) | OQ-10 |
| A-12 | Rated altitude 3000 m (700 hPa, IEC 60601-1 default) -> clearance factor 1.14 | SyR-043, 045, 047, 075 | OQ-17 |
| A-13 | Portable, non-transit-operable, mass ≤ 10 kg | SyR-066..068, 078 (IP21) | OQ-11 |
| A-14 | Adult patients | SyR-122 heart-rate range | OQ-15 |
| A-15 | CISPR 11 Group 1 (bio-impedance excitation is not intentional RF energy for treatment) | SyR-094, 095 | n/a |

## 3 Applicable standards and regulations

Editions are the latest known to the author. FDA recognition numbers and EU harmonization status are
**TBD-verify** (OQ-22).

| Standard / regulation | Edition | Applies? | Why | SyR |
|---|---|---|---|---|
| IEC 60601-1 (US: ANSI/AAMI ES60601-1; EU: EN 60601-1) | 2005+A1:2012+A2:2020 (Ed 3.2) | Yes | General safety and EP of ME equipment | 001..006, 008..066, 069..071, 075, 079..080, 087..093, 151, 154, 159, 163..168, 178..180, 190 |
| IEC 60601-1-2 | 2014+A1:2020 (Ed 4.1) | Yes | EMC, home healthcare immunity levels, Class B emissions | 094..111 |
| IEC 60601-1-6 | 2010+A1:2013+A2:2020 | Yes | Usability (via IEC 62366-1) | 148 |
| IEC 60601-1-8 | 2006+A1:2012+A2:2020 | Conditional (OQ-5) | Alarm systems (needed if IEC 60601-2-27 alarms are claimed) | 091, 141..147 |
| IEC 60601-1-11 | 2015+A1:2020 (Ed 2.1) | Yes | Home healthcare environment | 002, 007, 009, 015, 054..055, 066..068, 072..080, 088, 091, 147, 150, 152, 178 |
| IEC 60601-2-27 | 2011 + Cor 2012 (Ed 3) | Baseline (OQ-4) | ECG monitoring EP; scope excludes home monitors, so clauses are applied as state of the art | 002, 005, 037, 051..053, 099, 111, 113..126, 141, 145 |
| IEC 60601-2-25 | 2011 (Ed 2) | No (OQ-4) | Diagnostic 12-lead ECG; applies only if diagnostic claims (bandwidth 0.05-150 Hz) | none |
| IEC 60601-2-47 | 2012 (Ed 2) | No (OQ-4) | Ambulatory (Holter) ECG; 200 W mains device is not body-worn | none |
| ISO 80601-2-56 | 2017+A1:2018 (Ed 3 at FDIS, July 2026) | Conditional (OQ-6) | Clinical thermometers, if body temperature is reported | 131..136 |
| ANSI/AAMI EC12 | 2000 (R2015) | Conditional (OQ-14) | Disposable ECG electrodes, if supplied or specified | 127..130 |
| 21 CFR 898 | current | Yes (US) | Mandatory performance standard for electrode lead wires and patient cables | 048, 049 |
| IEC 62133-2 | 2017+A1:2021 | Yes | Li-ion cell and battery safety (referenced by IEC 60601-1 A2) | 081, 083..086 |
| UN Manual of Tests and Criteria §38.3 (IEC 62281 equivalent) | Rev. 8 | Yes | Lithium battery transport | 082, 189 |
| IEC 61000-3-2 | 2018+A1:2020 | Yes | Harmonics, 200 W > 75 W, Class A | 096 |
| IEC 61000-3-3 | 2013+A1:2017+A2:2021 | Yes | Flicker | 097 |
| CISPR 11 | 2015+A1:2016+A2:2019 (as dated in IEC 60601-1-2) | Yes | Emissions Group 1 Class B | 094, 095 |
| IEC 62304 | 2006+A1:2015 | Yes | Software life cycle | 153, 155 |
| IEC 62366-1 | 2015+A1:2020 | Yes | Usability engineering, lay users | 148..150 |
| ISO 14971 | 2019 | Yes | Risk management process | 139, 140, 160..162 |
| ISO 15223-1 | 2021 | Yes | Label symbols | 169..171 |
| ISO 20417 | 2021 | Yes | Information supplied by the manufacturer | 152, 163, 172 |
| ISO 10993-1 (-5, -10, -23) | 2018 (2025 edition transition TBD-verify) | Yes | Skin-contacting materials | 180..183 |
| IEC 81001-5-1 / FD&C Act §524B / MDR Annex I §17 | 2021 / current | Conditional (OQ-9) | Cybersecurity, only if connected | 156..159 |
| Directive 2014/53/EU (RED), 47 CFR 15 | current | Conditional (OQ-9) | Only if a radio is fitted | 112 |
| EU MDR 2017/745 (Annex I §23, Art 10, 20, 27), Reg. (EU) 2021/2226 | current | Yes | Labelling, IFU language, paper IFU for lay users, CE, UDI | 172..174, 176 |
| 21 CFR 801, 830 | current | Yes (US) | Labelling, UDI, Rx | 175, 177 |
| RoHS 2011/65/EU + (EU) 2015/863 | current | Yes (category 8) | Restricted substances | 184 |
| REACH 1907/2006 Art 33, WFD SCIP | current | Yes | SVHC communication | 185 |
| WEEE 2012/19/EU, EN 50419 | current | Yes | Crossed-out bin marking | 186 |
| Batteries Regulation (EU) 2023/1542 | current | Yes | Battery labelling, removability (MD derogation TBD-verify) | 187, 188 |
| IEC 62353 | 2014 | Yes (service) | Recurrent and after-repair tests | 190 |
| IEC 60601-1-10, -1-12, 60601-2-xx others | n/a | No | No closed-loop control, no EMS environment | none |
| EU 2019/1782 (EPS ecodesign), US DOE 10 CFR 430 EPS | current | Open (OQ-19) | Only if an external power supply is used; medical exemptions TBD-verify | none |
| ISO 13485:2016 / 21 CFR 820 (QMSR, in force 2 Feb 2026) | | Process, not product | QMS for design controls | none |

## 4 Requirements by standard and topic

Columns: ID, requirement, type, parent clause, verification method (I/A/D/T). Verification level is
`system` for all; status is `draft`. Rationales are in the CSV.

### 1 Classification and general (IEC 60601-1, -1-11)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-001 | The system shall be Class II ME equipment that is also internally powered, as defined in IEC 60601-1 §6.2. | constraint | IEC60601-1:2005+A2:2020§6.2 | I |
| SyR-002 | The patient applied part (ECG, bio-impedance and skin-temperature electrodes with their lead wires) shall be a defibrillation-proof type CF applied part as defined in IEC 60601-1 §6.2. | safety | IEC60601-1:2005+A2:2020§6.2; IEC60601-1:2005+A2:2020§8.5.5; IEC60601-2-27:2011§201.6.2; IEC60601-1-11:2015+A1:2020§8.2 | I |
| SyR-003 | The system shall be rated for continuous operation as defined in IEC 60601-1 §6.6. | constraint | IEC60601-1:2005+A2:2020§6.6; IEC60601-1:2005+A2:2020§7.2.11 | I |
| SyR-004 | The system shall maintain basic safety and essential performance for an expected service life of TBD years. | constraint | IEC60601-1:2005+A2:2020§4.4 | A |
| SyR-005 | The risk management file shall list the essential performance of the system, with the acceptance limit of each item, per IEC 60601-1 §4.3. | regulatory | IEC60601-1:2005+A2:2020§4.3; IEC60601-2-27:2011§201.4.3 | I |
| SyR-006 | The system shall remain free of unacceptable risk under each single fault condition listed in IEC 60601-1 §4.7 and §13.2. | safety | IEC60601-1:2005+A2:2020§4.7; IEC60601-1:2005+A2:2020§13.2 | T |
| SyR-007 | The system shall meet every applicable requirement of IEC 60601-1-11 for use by a lay operator in the home healthcare environment. | regulatory | IEC60601-1-11:2015+A1:2020§1 | I |
| SyR-008 | Any external power supply or charger delivered with the system shall be part of the ME equipment and comply with IEC 60601-1. | constraint | IEC60601-1:2005+A2:2020§16.1; IEC60601-1:2005+A2:2020§4.10 | I |

### 2 Supply mains and power input (IEC 60601-1 §4.10, §4.11, §7.2, §8.11, §11.8)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-009 | The system shall meet its specifications at any supply mains voltage from 90 V to 264 V a.c. | performance | IEC60601-1:2005+A2:2020§4.10.2; IEC60601-1-11:2015+A1:2020§4.2 | T |
| SyR-010 | The system shall meet its specifications at any supply mains frequency from 47 Hz to 63 Hz. | performance | IEC60601-1:2005+A2:2020§4.10.2 | T |
| SyR-011 | The system enclosure shall be marked with the rated supply voltage range 100-240 V, the rated frequency 50/60 Hz and the nature of supply (a.c. symbol IEC 60417-5032). | regulatory | IEC60601-1:2005+A2:2020§7.2.6 | I |
| SyR-012 | The system enclosure shall be marked with the rated power input in W, VA or A. | regulatory | IEC60601-1:2005+A2:2020§7.2.7 | I |
| SyR-013 | The steady-state power input measured at rated supply voltage shall be at most 110 % of the marked rated power input (220 W for a 200 W marking). | performance | IEC60601-1:2005+A2:2020§4.11 | T |
| SyR-014 | One second after disconnection of the mains plug, the voltage between the plug pins shall be ≤ 60 V, or the stored charge between them ≤ 45 µC. | safety | IEC60601-1:2005+A2:2020§8.4.3 | T |
| SyR-015 | The system shall have a means to isolate its circuits from the supply mains on all poles simultaneously. | safety | IEC60601-1:2005+A2:2020§8.11.1; IEC60601-1-11:2015+A1:2020§8.2 | I |
| SyR-016 | The system shall have an over-current protective device in at least one supply mains lead. | safety | IEC60601-1:2005+A2:2020§8.11.5 | I |
| SyR-017 | Every mains appliance coupler of the system shall comply with IEC 60320-1. | interface | IEC60601-1:2005+A2:2020§8.11.3 | I |
| SyR-018 | After an interruption of supply mains of any duration followed by restoration, the system shall present no hazardous situation other than interruption of its intended function. | safety | IEC60601-1:2005+A2:2020§11.8 | T |

### 3 Leakage and patient auxiliary currents (IEC 60601-1 §8.7, Tables 3 and 4; type CF)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-019 | The touch current in NC shall be ≤ 100 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-020 | The touch current in SFC shall be ≤ 500 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-021 | The d.c. patient leakage current of the type CF applied part in NC shall be ≤ 10 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-022 | The d.c. patient leakage current of the type CF applied part in SFC shall be ≤ 50 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-023 | The a.c. patient leakage current of the type CF applied part in NC shall be ≤ 10 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-024 | The a.c. patient leakage current of the type CF applied part in SFC shall be ≤ 50 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-025 | The patient leakage current with mains voltage (264 V) applied to the type CF applied part shall be ≤ 50 µA. | safety | IEC60601-1:2005+A2:2020§8.7.4.7 | T |
| SyR-026 | The d.c. total patient leakage current (all ECG, bio-impedance and temperature patient connections tied together) in NC shall be ≤ 50 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-027 | The d.c. total patient leakage current (all patient connections tied together) in SFC shall be ≤ 100 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-028 | The a.c. total patient leakage current (all ECG, bio-impedance and temperature patient connections tied together) in NC shall be ≤ 50 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-029 | The a.c. total patient leakage current (all patient connections tied together) in SFC shall be ≤ 100 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-030 | The total patient leakage current with mains voltage (264 V) applied to the applied part shall be ≤ 100 µA. | safety | IEC60601-1:2005+A2:2020§8.7.4.7 | T |
| SyR-031 | The d.c. patient auxiliary current between any patient connections in NC shall be ≤ 10 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-032 | The d.c. patient auxiliary current between any patient connections in SFC shall be ≤ 50 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-033 | The a.c. patient auxiliary current between any patient connections at frequencies up to 1 kHz in NC shall be ≤ 10 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-034 | The a.c. patient auxiliary current between any patient connections at frequencies up to 1 kHz in SFC shall be ≤ 50 µA. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-035 | The a.c. patient auxiliary current at a frequency f above 1 kHz (bio-impedance excitation, a.c. lead-off detection) in NC shall be ≤ 10 µA x (f / 1 kHz) and ≤ 10 mA r.m.s. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-036 | The a.c. patient auxiliary current at a frequency f above 1 kHz in SFC shall be ≤ 50 µA x (f / 1 kHz) and ≤ 10 mA r.m.s. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-037 | The d.c. current through any single ECG patient electrode, including lead-off detection current, shall be ≤ 0.1 µA [TBD-verify]. | safety | IEC60601-2-27:2011§201.12.4 | T |

### 4 Insulation: dielectric strength, creepage and clearance (IEC 60601-1 §8.8, §8.9)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-038 | The insulation between mains parts and the applied part (2 MOPP) shall withstand 4000 V a.c. r.m.s. for 1 min without breakdown. | safety | IEC60601-1:2005+A2:2020§8.8.3; IEC60601-1:2005+A2:2020§8.5.1 | T |
| SyR-039 | The insulation between mains parts and accessible parts of the enclosure (2 MOOP) shall withstand 3000 V a.c. r.m.s. for 1 min without breakdown. | safety | IEC60601-1:2005+A2:2020§8.8.3 | T |
| SyR-040 | The insulation between the type CF applied part and the enclosure, signal input/output parts and other parts (1 MOPP, working voltage 264 V) shall withstand 1500 V a.c. r.m.s. for 1 min without breakdown. | safety | IEC60601-1:2005+A2:2020§8.5.2.1; IEC60601-1:2005+A2:2020§8.8.3 | T |
| SyR-041 | The dielectric strength tests shall be run after humidity preconditioning at 93 % ± 3 % RH for 48 h and with the system at operating temperature. | test | IEC60601-1:2005+A2:2020§5.7; IEC60601-1:2005+A2:2020§8.8.3 | T |
| SyR-042 | The creepage distance between mains parts and the applied part (2 MOPP) shall be ≥ 8 mm. | safety | IEC60601-1:2005+A2:2020§8.9.1; IEC60601-1:2005+A2:2020§8.9.4 | I |
| SyR-043 | The clearance between mains parts and the applied part (2 MOPP) shall be ≥ 5.7 mm. | safety | IEC60601-1:2005+A2:2020§8.9.1 | I |
| SyR-044 | The creepage distance between the applied part and the enclosure or other parts (1 MOPP, 264 V) shall be ≥ 4 mm. | safety | IEC60601-1:2005+A2:2020§8.9.1 | I |
| SyR-045 | The clearance between the applied part and the enclosure or other parts (1 MOPP, 264 V) shall be ≥ 2.9 mm. | safety | IEC60601-1:2005+A2:2020§8.9.1 | I |
| SyR-046 | The creepage distance of reinforced insulation between mains parts and accessible parts (2 MOOP) shall be ≥ 5.0 mm. | safety | IEC60601-1:2005+A2:2020§8.9.1 | I |
| SyR-047 | The clearance of reinforced insulation between mains parts and accessible parts (2 MOOP) shall be ≥ 4.6 mm. | safety | IEC60601-1:2005+A2:2020§8.9.1 | I |

### 5 Applied part, patient connectors and defibrillation protection (IEC 60601-1 §8.5.2.3, §8.5.5; IEC 60601-2-27; 21 CFR 898)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-048 | Every patient lead-wire connector, when disconnected, shall have no conductive part that can contact a flat conductive plate of 100 mm diameter [TBD-verify]. | safety | IEC60601-1:2005+A2:2020§8.5.2.3; 21CFR§898.12 | T |
| SyR-049 | Every patient lead-wire connector shall be impossible to insert into a mains socket-outlet or into the mains end of a detachable power supply cord. | safety | IEC60601-1:2005+A2:2020§8.5.2.3; 21CFR§898.12 | T |
| SyR-050 | After 5000 V defibrillation pulses of both polarities applied in common and differential mode to the applied part, the peak voltage between any accessible part (enclosure, signal input/output parts, other patient connections) and earth shall be ≤ 1 V in the test circuit of IEC 60601-1 Figures 9 and 10. | safety | IEC60601-1:2005+A2:2020§8.5.5.1 | T |
| SyR-051 | With the system connected to the patient electrodes, the energy delivered by a defibrillator into a 100 Ω load shall be reduced by ≤ 10 %. | safety | IEC60601-1:2005+A2:2020§8.5.5.2; IEC60601-2-27:2011§201.8.5.5.2 | T |
| SyR-052 | The system shall resume ECG display and heart-rate measurement ≤ 10 s [TBD-verify] after a defibrillation pulse. | performance | IEC60601-1:2005+A2:2020§8.5.5.1; IEC60601-2-27:2011§201.8.5.5.1 | T |
| SyR-053 | The ECG lead wires shall be identified by the IEC or AHA colour and letter code of IEC 60601-2-27 [TBD-verify table number]. | interface | IEC60601-2-27:2011§201.7.4.101 | I |
| SyR-054 | Every patient-applied cable and lead wire shall maintain basic safety and essential performance after the cleaning and disinfection procedure in the IFU is repeated TBD times. | environmental | IEC60601-1:2005+A2:2020§11.6.6; IEC60601-1-11:2015+A1:2020§8.4 | T |

### 6 Temperatures, fire and acoustic energy (IEC 60601-1 §9.6, §11.1, §11.3, §13)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-055 | The surface temperature of the applied part in skin contact for 10 min or longer shall be ≤ 43 °C at the maximum rated ambient temperature of 40 °C. | safety | IEC60601-1:2005+A2:2020§11.1.2.1; IEC60601-1-11:2015+A1:2020§4.2 | T |
| SyR-056 | If any applied-part surface exceeds 41 °C, the IFU shall state the maximum surface temperature and the clinical effects of contact at that temperature. | regulatory | IEC60601-1:2005+A2:2020§11.1.2.1 | I |
| SyR-057 | Accessible enclosure surfaces that a person can touch for 1 min or longer shall be ≤ 48 °C at the maximum rated ambient temperature of 40 °C. | safety | IEC60601-1:2005+A2:2020§11.1.2.2 | T |
| SyR-058 | Accessible surfaces touched for 10 s to 1 min shall be ≤ 51 °C for metal, ≤ 56 °C for glass or ceramic and ≤ 60 °C for plastic at the maximum rated ambient temperature of 40 °C. | safety | IEC60601-1:2005+A2:2020§11.1.2.2 | T |
| SyR-059 | In NC at 40 °C ambient, every component and insulation temperature shall remain within its rated temperature and within IEC 60601-1 Table 22. | safety | IEC60601-1:2005+A2:2020§11.1.1 | T |
| SyR-060 | In every single fault condition of IEC 60601-1 §13.2, the system shall emit no flames, molten metal or toxic substances. | safety | IEC60601-1:2005+A2:2020§13.1.2 | T |
| SyR-061 | Every enclosure part that acts as fire enclosure shall have a flammability classification of V-1 or better per IEC 60695-11-10 [TBD-verify]. | safety | IEC60601-1:2005+A2:2020§11.3 | T |
| SyR-062 | The A-weighted sound level to which the patient or operator is exposed shall be ≤ 80 dB(A) as a 24 h equivalent level. | safety | IEC60601-1:2005+A2:2020§9.6.2.1 | T |
| SyR-063 | The C-weighted peak impulse sound pressure level shall be ≤ 140 dB(C). | safety | IEC60601-1:2005+A2:2020§9.6.2.1 | T |

### 7 Mechanical strength and stability (IEC 60601-1 §9.4, §15.3; IEC 60601-1-11 §10)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-064 | The enclosure shall show no damage that reduces basic safety after a steady force of 250 N ± 10 N for 5 s applied over a 30 mm diameter circular area. | safety | IEC60601-1:2005+A2:2020§15.3.2 | T |
| SyR-065 | The enclosure shall show no damage that reduces basic safety after the impact of a 500 g, 50 mm diameter steel ball dropped from 1.3 m. | safety | IEC60601-1:2005+A2:2020§15.3.3 | T |
| SyR-066 | The system shall maintain basic safety after the drop test of IEC 60601-1 §15.3.4.2 for portable ME equipment from 50 mm [TBD by mass]. | safety | IEC60601-1:2005+A2:2020§15.3.4.2; IEC60601-1-11:2015+A1:2020§10.1 | T |
| SyR-067 | The system shall maintain basic safety and essential performance after the shock test of IEC 60601-1-11 §10.1 per IEC 60068-2-27 [severity TBD-verify]. | environmental | IEC60601-1-11:2015+A1:2020§10.1 | T |
| SyR-068 | The system shall maintain basic safety and essential performance after the random vibration test of IEC 60601-1-11 §10.1 per IEC 60068-2-64 [severity TBD-verify]. | environmental | IEC60601-1-11:2015+A1:2020§10.1 | T |
| SyR-069 | Thermoplastic enclosure parts shall show no distortion that reduces basic safety after 7 h at the greater of 70 °C or 10 °C above the maximum measured part temperature. | safety | IEC60601-1:2005+A2:2020§15.3.6 | T |
| SyR-070 | The system shall remain upright when placed in any position of intended use on a plane inclined at 5°. | safety | IEC60601-1:2005+A2:2020§9.4.2.1 | T |
| SyR-071 | The system shall remain upright when placed in its transport position on a plane inclined at 10°. | safety | IEC60601-1:2005+A2:2020§9.4.2.1 | T |
| SyR-072 | The system shall present no accessible part that fits entirely in the small-parts cylinder and no cord that forms a loop larger than the limits of IEC 60601-1-11 [TBD-verify]. | safety | IEC60601-1-11:2015+A1:2020§8.1 | A |

### 8 Environment and ingress (IEC 60601-1-11 §4.2, §8.3; IEC 60601-1 §11.6)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-073 | The system shall meet its specifications at ambient temperatures from +5 °C to +40 °C. | environmental | IEC60601-1-11:2015+A1:2020§4.2.3 | T |
| SyR-074 | The system shall meet its specifications at relative humidity from 15 % to 93 % non-condensing, at water vapour pressure ≤ 50 hPa. | environmental | IEC60601-1-11:2015+A1:2020§4.2.3 | T |
| SyR-075 | The system shall meet its specifications at atmospheric pressure from 700 hPa to 1060 hPa. | environmental | IEC60601-1-11:2015+A1:2020§4.2.3; IEC60601-1:2005+A2:2020§7.9.3.1 | T |
| SyR-076 | The system shall meet its specifications after transport and storage between uses at ambient temperatures from -25 °C to +70 °C at relative humidity up to 93 % non-condensing. | environmental | IEC60601-1-11:2015+A1:2020§4.2.2 | T |
| SyR-077 | After removal from storage at -25 °C or +70 °C into a 20 °C environment, the system shall provide its essential performance within TBD min. | environmental | IEC60601-1-11:2015+A1:2020§4.2.3; IEC60601-1-11:2015+A1:2020§7.4 | T |
| SyR-078 | The enclosure shall provide ingress protection IP21 per IEC 60529 with basic safety and essential performance maintained during and after the test. | environmental | IEC60601-1-11:2015+A1:2020§8.3.1 | T |
| SyR-079 | The system shall maintain basic safety after the spillage test of IEC 60601-1 §11.6.3 with the liquid volume defined in the RMF [TBD]. | environmental | IEC60601-1:2005+A2:2020§11.6.3 | T |
| SyR-080 | The enclosure shall maintain basic safety and essential performance after TBD cycles of the cleaning and disinfection procedure in the IFU. | environmental | IEC60601-1:2005+A2:2020§11.6.6; IEC60601-1-11:2015+A1:2020§8.4 | T |

### 9 Internal battery (IEC 60601-1 §15.4.3, §15.4.4; IEC 62133-2; UN 38.3)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-081 | Each Li-ion cell and battery pack [chemistry TBD] shall comply with IEC 62133-2:2017+A1:2021. | safety | IEC62133-2:2017+A1:2021§1; IEC60601-1:2005+A2:2020§15.4.3 | I |
| SyR-082 | Each Li-ion cell and battery pack shall pass UN Manual of Tests and Criteria tests T1 to T8, with a test summary per §38.3.5. | regulatory | UN-MTC-Rev8§38.3.4; UN-MTC-Rev8§38.3.5 | I |
| SyR-083 | The system shall inhibit battery charging whenever the cell temperature is outside the charging temperature range of the cell specification (TBD; 0 °C to 45 °C assumed). | safety | IEC62133-2:2017+A1:2021§5.6; IEC60601-1:2005+A2:2020§15.4.3 | T |
| SyR-084 | The system shall limit the charging voltage of each cell to the upper limit charging voltage of the cell specification (TBD; 4.20 V assumed). | safety | IEC62133-2:2017+A1:2021§5.6 | T |
| SyR-085 | The system shall limit the battery charging current to the maximum charging current of the cell specification (TBD mA). | safety | IEC62133-2:2017+A1:2021§5.6 | T |
| SyR-086 | The system shall stop battery discharge at a cell voltage ≥ the discharge cut-off voltage of the cell specification (TBD; 2.5 V assumed). | safety | IEC62133-2:2017+A1:2021§5.6 | T |
| SyR-087 | A short circuit applied at any point of the battery circuit outside the cell shall cause no fire, no molten metal and no cell venting. | safety | IEC60601-1:2005+A2:2020§15.4.3.5; IEC60601-1:2005+A2:2020§13.2 | T |
| SyR-088 | The system shall indicate to the operator the state of charge of the internal battery with a resolution of TBD %. | functional | IEC60601-1:2005+A2:2020§15.4.4; IEC60601-1-11:2015+A1:2020§8.4 | D |
| SyR-089 | The system shall indicate to the operator whether it is operating from supply mains or from the internal battery. | functional | IEC60601-1:2005+A2:2020§15.4.4 | D |
| SyR-090 | The system shall indicate to the operator when the internal battery is charging. | functional | IEC60601-1:2005+A2:2020§15.4.4 | D |
| SyR-091 | The system shall warn the operator ≥ TBD min before the internal battery can no longer sustain essential performance. | functional | IEC60601-1-11:2015+A1:2020§8.4; IEC60601-1-8:2006+A2:2020§6.1; IEC60601-2-27:2011§201.11.8 | T |
| SyR-092 | If the battery can be replaced by the operator, the battery compartment shall be marked with the battery type and polarity. | regulatory | IEC60601-1:2005+A2:2020§7.3.3 | I |
| SyR-093 | If the battery can be replaced by the operator, the IFU shall warn that replacement with an incorrect battery or by untrained personnel can result in a hazard. | regulatory | IEC60601-1:2005+A2:2020§7.9.2.14; IEC60601-1:2005+A2:2020§15.4.3.4 | I |

### 10 EMC, home healthcare levels (IEC 60601-1-2 Ed 4.1; CISPR 11; IEC 61000-3-2/-3-3)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-094 | The system shall meet CISPR 11 Group 1 Class B limits for conducted emissions from 150 kHz to 30 MHz on the a.c. mains port. | regulatory | IEC60601-1-2:2014+A1:2020§7.1; CISPR11:2015+A2:2019§6 | T |
| SyR-095 | The system shall meet CISPR 11 Group 1 Class B limits for radiated emissions from 30 MHz to 1 GHz. | regulatory | IEC60601-1-2:2014+A1:2020§7.1; CISPR11:2015+A2:2019§6 | T |
| SyR-096 | The harmonic currents drawn from the a.c. mains shall be within the IEC 61000-3-2 Class A limits (3rd 2.30 A, 5th 1.14 A, 7th 0.77 A, 9th 0.40 A, 11th 0.33 A, 13th 0.21 A, 15th to 39th 0.15 A x 15/n, 2nd 1.08 A, 4th 0.43 A, 6th 0.30 A, 8th to 40th 0.23 A x 8/n). | regulatory | IEC60601-1-2:2014+A1:2020§7.2.1; IEC61000-3-2:2018+A1:2020§7 | T |
| SyR-097 | The voltage fluctuations caused by the system shall be within IEC 61000-3-3 limits: Pst ≤ 1.0, Plt ≤ 0.65, dc ≤ 3.3 %, dmax ≤ 4 %. | regulatory | IEC60601-1-2:2014+A1:2020§7.2.2; IEC61000-3-3:2013+A2:2021§5 | T |
| SyR-098 | The system shall maintain basic safety and essential performance during electrostatic discharges to the enclosure of ±8 kV contact and ±2 kV, ±4 kV, ±8 kV, ±15 kV air. | environmental | IEC60601-1-2:2014+A1:2020§8.9 | T |
| SyR-099 | The system shall maintain basic safety and essential performance during electrostatic discharges to the patient electrodes and lead wires of ±8 kV contact and ±15 kV air. | environmental | IEC60601-1-2:2014+A1:2020§8.9; IEC60601-2-27:2011§202.8 | T |
| SyR-100 | The system shall maintain basic safety and essential performance in radiated RF fields of 10 V/m from 80 MHz to 2.7 GHz, 80 % AM at 1 kHz. | environmental | IEC60601-1-2:2014+A1:2020§8.9 | T |
| SyR-101 | The system shall maintain basic safety and essential performance in proximity fields from RF wireless communications equipment at the levels of IEC 60601-1-2 Table 9 (385 MHz 27 V/m; 450 MHz 28 V/m; 710, 745, 780 MHz 9 V/m; 810, 870, 930 MHz 28 V/m; 1720, 1845, 1970 MHz 28 V/m; 2450 MHz 28 V/m; 5240, 5500, 5785 MHz 9 V/m) at 0.3 m. | environmental | IEC60601-1-2:2014+A1:2020§8.10 | T |
| SyR-102 | The system shall maintain basic safety and essential performance in proximity magnetic fields of 8 A/m at 30 kHz, 65 A/m at 134.2 kHz and 7.5 A/m at 13.56 MHz. | environmental | IEC60601-1-2:2014+A1:2020§8.11 | T |
| SyR-103 | The system shall maintain basic safety and essential performance in power-frequency magnetic fields of 30 A/m at 50 Hz and 60 Hz. | environmental | IEC60601-1-2:2014+A1:2020§8.9 | T |
| SyR-104 | The system shall maintain basic safety and essential performance during electrical fast transients of ±2 kV at 100 kHz repetition on the a.c. mains port. | environmental | IEC60601-1-2:2014+A1:2020§8.9 | T |
| SyR-105 | The system shall maintain basic safety and essential performance during line-to-line surges of ±0.5 kV and ±1 kV on the a.c. mains port. | environmental | IEC60601-1-2:2014+A1:2020§8.9 | T |
| SyR-106 | The system shall maintain basic safety and essential performance with conducted RF disturbances on the a.c. mains port of 3 V r.m.s. from 150 kHz to 80 MHz and 6 V r.m.s. in the ISM and amateur radio bands, 80 % AM at 1 kHz. | environmental | IEC60601-1-2:2014+A1:2020§8.9 | T |
| SyR-107 | The system shall maintain basic safety and essential performance with conducted RF disturbances on the patient lead wires of 3 V r.m.s. from 150 kHz to 80 MHz and 6 V r.m.s. in the ISM and amateur radio bands, 80 % AM at 1 kHz. | environmental | IEC60601-1-2:2014+A1:2020§8.9 | T |
| SyR-108 | The system shall maintain basic safety and essential performance during voltage dips to 0 % UT for 0.5 cycle at 0°, 45°, 90°, 135°, 180°, 225°, 270° and 315°, to 0 % UT for 1 cycle and to 70 % UT for 25/30 cycles (50/60 Hz). | environmental | IEC60601-1-2:2014+A1:2020§8.9 | T |
| SyR-109 | During and after a supply mains interruption to 0 % UT for 250/300 cycles (50/60 Hz), the system shall maintain basic safety and essential performance from the internal battery. | environmental | IEC60601-1-2:2014+A1:2020§8.9; IEC60601-1:2005+A2:2020§11.8 | T |
| SyR-110 | The accompanying documents shall contain the EMC information required by IEC 60601-1-2 §5.2 (essential performance, environment, compliance levels, warnings on portable RF equipment within 30 cm). | regulatory | IEC60601-1-2:2014+A1:2020§5.2 | I |
| SyR-111 | The system EMC test plan shall define the pass/fail criteria of each essential performance item and the ECG test signal used during immunity tests. | test | IEC60601-1-2:2014+A1:2020§5.1; IEC60601-2-27:2011§202.8 | I |
| SyR-112 | If the system contains a radio transmitter, it shall comply with Directive 2014/53/EU article 3.2 and 47 CFR Part 15 Subpart C. | regulatory | EU-RED-2014/53§3.2; 21CFR§47-15.247 | T |

### 11 ECG performance (IEC 60601-2-27 adopted as baseline; all values TBD-verify)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-113 | The ECG channel shall reproduce differential input signals of ±5 mV varying at up to 320 mV/s, superimposed on a d.c. electrode offset of ±300 mV, with an output amplitude change ≤ ±10 % [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-114 | The ECG input impedance shall be ≥ 2.5 MΩ at 10 Hz, verified as ≤ 20 % amplitude reduction with 620 kΩ in parallel with 4.7 nF in series with each electrode [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-115 | With a 10 V r.m.s. 50 Hz and 60 Hz common-mode signal, a 51 kΩ in parallel with 47 nF electrode imbalance and ±300 mV d.c. offset, the ECG output referred to input shall be ≤ 1 mV peak-to-valley [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-116 | The ECG noise referred to input, with every electrode connected through 51 kΩ in parallel with 47 nF, shall be ≤ 30 µV peak-to-valley over 10 s [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-117 | The ECG amplitude response in monitoring mode shall be within +0.4 dB and -3 dB from 0.67 Hz to 40 Hz [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-118 | After a 3 mV, 100 ms rectangular input impulse, the ECG baseline displacement shall be ≤ 0.1 mV and the baseline slope ≤ 0.3 mV/s outside the impulse [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-119 | The ECG channel shall reproduce input signals with an amplitude error ≤ ±20 % or ±100 µV, whichever is greater [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-120 | The heart-rate meter shall exclude pacemaker pulses of ±2 mV to ±700 mV amplitude, 0.1 ms to 2.0 ms width and ≤ 100 µs rise time from the heart-rate count [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-121 | The heart-rate meter shall exclude T-waves of amplitude up to 1.2 mV from the heart-rate count [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-122 | The heart-rate meter shall measure heart rates from 30 bpm to 200 bpm (0.5 Hz to 3.33 Hz) for adult patients [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-123 | The heart-rate error shall be ≤ ±10 % or ±5 bpm, whichever is greater, over 30 bpm to 200 bpm (0.5 Hz to 3.33 Hz) [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-124 | The heart-rate meter shall indicate a step change of heart rate from 80 bpm to 120 bpm within 10 s [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-125 | The system shall indicate a disconnected or detached ECG electrode to the operator within 10 s [TBD-verify]. | functional | IEC60601-2-27:2011§201.12.4 | T |
| SyR-126 | If the system displays ECG waveforms, the displayed sweep speed shall be 25 mm/s ± 10 % and the displayed gain 10 mm/mV ± 10 % [TBD-verify]. | performance | IEC60601-2-27:2011§201.12.1.101 | T |
| SyR-127 | If the manufacturer supplies or specifies disposable ECG electrodes, they shall comply with ANSI/AAMI EC12. | constraint | ANSI/AAMI-EC12:2000(R2015)§4 | I |
| SyR-128 | Each specified disposable ECG electrode pair shall have an a.c. impedance ≤ 2 kΩ average and ≤ 3 kΩ individual at 10 Hz. | performance | ANSI/AAMI-EC12:2000(R2015)§4.2.1 | T |
| SyR-129 | Each specified disposable ECG electrode pair shall have a d.c. offset voltage ≤ 100 mV. | performance | ANSI/AAMI-EC12:2000(R2015)§4.2.2 | T |
| SyR-130 | Each specified disposable ECG electrode pair shall have a polarization potential ≤ 100 mV within 5 s after each of 4 defibrillation overload pulses. | performance | ANSI/AAMI-EC12:2000(R2015)§4.2.4 | T |

### 12 Temperature measurement (ISO 80601-2-56; applicability OQ-6)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-131 | The temperature measurement shall have a laboratory error ≤ ±0.3 °C over the rated output range. | performance | ISO80601-2-56:2017+A1:2018§201.101 | T |
| SyR-132 | The temperature measurement shall have a laboratory error ≤ ±0.4 °C over the rated extended output range. | performance | ISO80601-2-56:2017+A1:2018§201.101 | T |
| SyR-133 | The rated output range of the temperature measurement shall include 34.0 °C to 43.0 °C [TBD-verify]. | performance | ISO80601-2-56:2017+A1:2018§201.101 | T |
| SyR-134 | The displayed temperature shall have a resolution of 0.1 °C [TBD-verify]. | performance | ISO80601-2-56:2017+A1:2018§201.12.1 | I |
| SyR-135 | The clinical bias, limits of agreement and clinical repeatability of the temperature measurement shall be determined by a clinical study per ISO 80601-2-56 §201.102 and stated in the IFU. | regulatory | ISO80601-2-56:2017+A1:2018§201.102 | A |
| SyR-136 | The IFU shall state the reference body site, the operating mode (direct or adjusted) and the response time of the temperature measurement. | regulatory | ISO80601-2-56:2017+A1:2018§201.7.9.2 | I |

### 13 Bio-impedance measurement (no particular standard; IEC 60601-1 aux current + performance TBD)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-137 | The bio-impedance excitation current shall be within the patient auxiliary current limits of SyR-031 to SyR-036 at the chosen excitation frequency (TBD kHz) in NC and SFC. | safety | IEC60601-1:2005+A2:2020§8.7.3 | T |
| SyR-138 | The bio-impedance measurement error shall be ≤ ±1 % [TBD] over the range TBD Ω to TBD Ω at the excitation frequency of 50 kHz [TBD]. | performance | IEC60601-1:2005+A2:2020§4.3 | T |
| SyR-139 | The risk management file shall analyse interference of the bio-impedance excitation current with implanted pacemakers and ICDs that use minute-ventilation sensing. | safety | ISO14971:2019§5.4; IEC60601-1:2005+A2:2020§4.2 | A |
| SyR-140 | The IFU shall state the contraindication or warning for patients with implanted pacemakers or ICDs that results from the bio-impedance interference analysis. | regulatory | ISO14971:2019§8; IEC60601-1:2005+A2:2020§7.9.2 | I |

### 14 Alarm system (IEC 60601-1-8; applies if the system has alarms, OQ-5)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-141 | The alarm signals of every alarm condition shall indicate one of the three priorities of IEC 60601-1-8 §6.1.2 (high, medium, low). | functional | IEC60601-1-8:2006+A2:2020§6.1.2; IEC60601-2-27:2011§201.12.3 | D |
| SyR-142 | The visual alarm signal priority shall be correctly perceived by an operator at 4 m from the system and the alarm condition identified at 1 m [TBD-verify]. | performance | IEC60601-1-8:2006+A2:2020§6.3.2.2 | T |
| SyR-143 | The auditory alarm signals shall have the pulse and burst characteristics of IEC 60601-1-8 Table 3 and Table 4 with pulse fundamental frequency from 150 Hz to 1000 Hz. | performance | IEC60601-1-8:2006+A2:2020§6.3.3.1 | T |
| SyR-144 | The system shall restore the alarm settings in force before a power loss of ≤ 30 s. | functional | IEC60601-1-8:2006+A2:2020§6.7 | T |
| SyR-145 | The system shall generate an asystole alarm ≤ 10 s [TBD-verify] after the onset of asystole. | performance | IEC60601-2-27:2011§201.12.4.101 | T |
| SyR-146 | The system shall indicate the audio-paused, alarm-paused, audio-off and alarm-off states with the markings of IEC 60601-1-8 §6.8. | functional | IEC60601-1-8:2006+A2:2020§6.8 | I |
| SyR-147 | The alarm system design shall address an operator who is asleep or in another room of the home, per IEC 60601-1-11 §13 [TBD-verify]. | functional | IEC60601-1-11:2015+A1:2020§13; IEC60601-1-8:2006+A2:2020§6.3.3.2 | A |

### 15 Usability (IEC 62366-1, IEC 60601-1-6, IEC 60601-1-11)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-148 | The usability engineering file shall show the IEC 62366-1 process completed for the user groups lay patient and lay caregiver. | regulatory | IEC62366-1:2015+A1:2020§4; IEC60601-1-6:2010+A2:2020§4 | I |
| SyR-149 | The summative usability evaluation shall include ≥ 15 participants from each distinct user group. | test | IEC62366-1:2015+A1:2020§5.9 | T |
| SyR-150 | The summative evaluation shall cover every hazard-related use scenario, including electrode placement and lead-wire connection by a lay operator. | test | IEC62366-1:2015+A1:2020§5.7; IEC60601-1-11:2015+A1:2020§7.4 | T |
| SyR-151 | Safety-related markings shall be legible to an operator with corrected visual acuity of 0 on the log MAR scale at 1 m and at ambient illuminance from 100 lx to 1500 lx [TBD-verify]. | regulatory | IEC60601-1:2005+A2:2020§7.1.2 | T |
| SyR-152 | The IFU shall be written for lay operators at the reading level defined in the usability engineering file per IEC 60601-1-11 §7.4. | regulatory | IEC60601-1-11:2015+A1:2020§7.4; ISO20417:2021§6 | T |

### 16 Software and cybersecurity (IEC 62304, IEC 60601-1 §14, IEC 81001-5-1, FD&C Act §524B)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-153 | The system software shall be developed with the IEC 62304 process for software safety class TBD (class C assumed if an alarm failure can contribute to death). | regulatory | IEC62304:2006+A1:2015§4.3; IEC60601-1:2005+A2:2020§14.1 | I |
| SyR-154 | The PEMS development file shall include the PEMS validation plan and report per IEC 60601-1 §14.11. | regulatory | IEC60601-1:2005+A2:2020§14.11 | I |
| SyR-155 | The software documentation shall list each SOUP item with its version and known anomalies. | regulatory | IEC62304:2006+A1:2015§8.1.2; IEC62304:2006+A1:2015§7.1.3 | I |
| SyR-156 | If the system connects to any network or external device, it shall be developed with the IEC 81001-5-1 secure life-cycle process. | regulatory | IEC81001-5-1:2021§4; EU-MDR-2017/745§AnnexI-17.4 | I |
| SyR-157 | If the system can connect to the internet, the FDA submission shall include a software bill of materials and a postmarket vulnerability management plan. | regulatory | FD&C-Act§524B | I |
| SyR-158 | If the system accepts field software updates, it shall install only updates whose authenticity and integrity are verified cryptographically. | safety | IEC81001-5-1:2021§5.4; FD&C-Act§524B | T |
| SyR-159 | If the system connects to an IT network, the accompanying documents shall contain the IT-network information of IEC 60601-1 §14.13. | regulatory | IEC60601-1:2005+A2:2020§14.13 | I |

### 17 Risk management (ISO 14971)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-160 | The risk management file shall contain a risk management plan with risk acceptability criteria per ISO 14971 §4.4. | regulatory | ISO14971:2019§4.4; IEC60601-1:2005+A2:2020§4.2 | I |
| SyR-161 | Each risk control measure in the risk management file shall trace to a SyR with a recorded verification result. | regulatory | ISO14971:2019§7.2 | I |
| SyR-162 | The risk management file shall record an overall residual risk evaluation that the risk management plan criteria accept. | regulatory | ISO14971:2019§8 | I |

### 18 Labelling, IFU and UDI (IEC 60601-1 §7, ISO 15223-1, ISO 20417, EU MDR, 21 CFR 801/830)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-163 | The system shall be marked with the manufacturer name and address, model or type reference and serial number per IEC 60601-1 §7.2.2. | regulatory | IEC60601-1:2005+A2:2020§7.2.2; ISO20417:2021§6.1 | I |
| SyR-164 | The system shall be marked with the Class II symbol IEC 60417-5172. | regulatory | IEC60601-1:2005+A2:2020§7.2.6 | I |
| SyR-165 | The applied-part connector shall be marked with the defibrillation-proof type CF symbol IEC 60417-5336. | regulatory | IEC60601-1:2005+A2:2020§7.2.10 | I |
| SyR-166 | The system shall be marked with its IP code (IP21 minimum). | regulatory | IEC60601-1:2005+A2:2020§7.2.9 | I |
| SyR-167 | The system shall be marked with the mandatory action sign 'Follow instructions for use' ISO 7010-M002. | regulatory | IEC60601-1:2005+A2:2020§7.2.3 | I |
| SyR-168 | Markings and adhesive labels shall remain legible, attached and flat after rubbing for 15 s with distilled water, 15 s with methylated spirit and 15 s with isopropyl alcohol. | regulatory | IEC60601-1:2005+A2:2020§7.1.3 | T |
| SyR-169 | Every symbol on the device, packaging and IFU for which ISO 15223-1 defines a symbol shall be that ISO 15223-1 symbol, explained in the IFU. | regulatory | ISO15223-1:2021§4; EU-MDR-2017/745§AnnexI-23.1 | I |
| SyR-170 | The packaging shall carry the ISO 15223-1 temperature limit symbol with -25 °C to +70 °C and the humidity limit symbol. | regulatory | ISO15223-1:2021§5.3.7; ISO15223-1:2021§5.3.8 | I |
| SyR-171 | Single-use electrodes shall be labelled with the ISO 15223-1 'Do not re-use' and 'Use-by date' symbols. | regulatory | ISO15223-1:2021§5.4.2; ISO15223-1:2021§5.1.4 | I |
| SyR-172 | The label and IFU shall contain every element of EU MDR Annex I §23.2 and §23.4. | regulatory | EU-MDR-2017/745§AnnexI-23; ISO20417:2021§6 | I |
| SyR-173 | The system shall be supplied with a paper IFU in the official language of each EU member state where it is sold. | regulatory | EU-MDR-2017/745§10.11; EU-2021/2226§3 | I |
| SyR-174 | The device label and every higher packaging level shall carry an EU UDI carrier in AIDC and human-readable form. | regulatory | EU-MDR-2017/745§27; EU-MDR-2017/745§AnnexVI-PartC | I |
| SyR-175 | The device label and every package shall carry a US UDI in plain text and AIDC form. | regulatory | 21CFR§801.20; 21CFR§801.45 | I |
| SyR-176 | The system shall carry the CE marking followed by the notified-body identification number. | regulatory | EU-MDR-2017/745§20 | I |
| SyR-177 | If the device is prescription-only in the US, the label shall carry 'Rx only'. | regulatory | 21CFR§801.109 | I |
| SyR-178 | The IFU shall contain every element of IEC 60601-1 §7.9.2 and IEC 60601-1-11 §7.4. | regulatory | IEC60601-1:2005+A2:2020§7.9.2; IEC60601-1-11:2015+A1:2020§7.4 | I |
| SyR-179 | The technical description shall contain every element of IEC 60601-1 §7.9.3. | regulatory | IEC60601-1:2005+A2:2020§7.9.3 | I |

### 19 Biocompatibility (ISO 10993-1; IEC 60601-1 §11.7)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-180 | Every patient-contacting material (electrodes, electrode gel, lead wires, sensor housing) shall have a biological evaluation per ISO 10993-1 for a surface device on intact skin with contact duration category TBD. | safety | ISO10993-1:2018§5; IEC60601-1:2005+A2:2020§11.7 | A |
| SyR-181 | Every patient-contacting material shall show no cytotoxic potential (cell viability ≥ 70 %) per ISO 10993-5. | safety | ISO10993-1:2018§AnnexA; ISO10993-5:2009§8 | T |
| SyR-182 | Every patient-contacting material shall show no sensitization per ISO 10993-10. | safety | ISO10993-1:2018§AnnexA; ISO10993-10:2021 | T |
| SyR-183 | Every patient-contacting material shall show no irritation per ISO 10993-23. | safety | ISO10993-1:2018§AnnexA; ISO10993-23:2021 | T |

### 20 EU materials and end-of-life (RoHS, REACH, WEEE, Batteries Regulation)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-184 | Every homogeneous material of the system shall contain ≤ 0.1 % by weight of each of lead, mercury, hexavalent chromium, PBB, PBDE, DEHP, BBP, DBP and DIBP, and ≤ 0.01 % by weight of cadmium, except under an Annex III or Annex IV exemption. | regulatory | EU-RoHS-2011/65§4; EU-RoHS-2011/65§AnnexII | I |
| SyR-185 | For every article of the system that contains a REACH Candidate List substance above 0.1 % by weight, the safe-use information shall be provided to recipients and the SCIP database. | regulatory | EC-REACH-1907/2006§33; EU-WFD-2008/98§9 | I |
| SyR-186 | The system shall be marked with the crossed-out wheeled bin symbol per EN 50419. | regulatory | EU-WEEE-2012/19§14 | I |
| SyR-187 | The battery shall be marked with the separate-collection symbol and the information label of Regulation (EU) 2023/1542 Article 13. | regulatory | EU-Batteries-2023/1542§13 | I |
| SyR-188 | The battery shall be removable and replaceable by the end user per Regulation (EU) 2023/1542 Article 11, unless an Article 11 derogation for medical devices applies [TBD-verify]. | regulatory | EU-Batteries-2023/1542§11 | A |
| SyR-189 | The shipping package of the system shall carry the lithium battery mark when required by IATA DGR packing instruction 966/967 and 49 CFR 173.185. | regulatory | UN-MTC-Rev8§38.3.5; 21CFR§49-173.185 | I |

### 21 Service and field testing (IEC 62353)

| ID | Requirement | Type | Parent (standard clause) | V |
|---|---|---|---|---|
| SyR-190 | The system shall allow measurement of equipment leakage current and applied-part leakage current per IEC 62353 without opening the enclosure. | production | IEC62353:2014§5.3 | D |

## 5 Open questions

| # | Question | Why it matters / SyR affected | Proposed default |
|---|---|---|---|
| OQ-1 | Is "Class II" also the electrical protection class (no protective earth)? Will the risk analysis treat the enclosure as a part the patient touches? | Class I adds protective earth, earth leakage 5/10 mA and line-earth surge, and changes the insulation diagram. If the patient touches the enclosure, mains-to-enclosure becomes 2 MOPP (4000 V, 8 mm) instead of 2 MOOP (SyR-001, 038..047, 164) | Class II, enclosure = MOOP |
| OQ-2 | Confirm regulatory class: FDA Class II product code / predicate; EU IIa vs IIb. MDR Rule 10 gives IIb if monitored vital-parameter variations could cause immediate danger, as with alarmed ECG monitoring | Notified-body route, clinical evidence, SyR-176 | IIa |
| OQ-3 | Applied part type: CF defibrillation-proof (chosen) or BF? | CF limits are 10x tighter (10 µA vs 100 µA patient leakage, 50 µA vs 5000 µA mains-on-AP). IEC 60601-2-27 requires CF for ECG (TBD-verify). Defibrillation-proofing adds SyR-050..052 | CF, defibrillation-proof |
| OQ-4 | Intended use of the ECG function: continuous monitoring with alarms (IEC 60601-2-27), diagnostic recording (IEC 60601-2-25) or ambulatory recording (IEC 60601-2-47)? Number of leads? | Selects bandwidth (0.67-40 Hz vs 0.05-150 Hz), alarm needs, HR requirements (SyR-113..126). IEC 60601-2-27 scope excludes home monitors | 2-27 clauses as baseline |
| OQ-5 | Does the system have an alarm system (physiological alarms, technical alarms, distributed alarms to a caregiver)? | IEC 60601-1-8 applicability, SyR-091, 141..147 | Yes, if 2-27 |
| OQ-6 | Does the temperature channel claim body (core) temperature, or display skin temperature only? | ISO 80601-2-56 applies fully if body temperature is claimed (clinical accuracy study, SyR-131..136) | Apply 80601-2-56 |
| OQ-7 | Bio-impedance: clinical parameter (respiration, thoracic fluid, body composition), excitation frequency and current, measurement range and accuracy | Auxiliary-current limit scales with frequency (SyR-035..036, 137..140); EP definition | 50 kHz, values TBD |
| OQ-8 | Battery: chemistry, role (backup only or portable operation), required runtime, low-battery warning time, charging temperature window, whether mains interruption must be bridged without loss of EP | SyR-018, 081..093, 109 | Li-ion, backup with EP maintained |
| OQ-9 | Connectivity: radio (BLE, Wi-Fi, cellular), network, cloud, app, field software update? | RED/FCC, IEC 81001-5-1, FDA §524B (SyR-112, 156..159) | None until confirmed |
| OQ-10 | What is the 200 W: rated mains input power, peak or output? What consumes it? 200 W is high for an ECG/BioZ/temperature device | Harmonics (SyR-096), heating and temperature limits (SyR-055..059), power marking (SyR-012, 013), fan noise (SyR-062) | Rated input power |
| OQ-11 | Form factor: mass, portable or stationary, transit-operable, any hand-held or body-worn module? | IP21 vs IP22 (SyR-078), drop height (SyR-066), shock/vibration severity (SyR-067, 068) | Portable ≤ 10 kg, IP21 |
| OQ-12 | Expected service life (years) and cleaning frequency | SyR-004, 054, 080 | TBD |
| OQ-13 | Electrode contact duration per use and cumulative: limited (≤ 24 h), prolonged (24 h-30 d) or long-term (> 30 d)? | ISO 10993-1 endpoints (SyR-180..183), skin temperature limit applies at ≥ 10 min (SyR-055) | Prolonged |
| OQ-14 | Electrodes: single-use gel electrodes or reusable dry electrodes? Supplied by the manufacturer or third party? Cleaning agents and cycles for lay users? | ANSI/AAMI EC12 (SyR-127..130), single-use labelling (SyR-171), cleaning (SyR-054, 080) | Single-use, specified |
| OQ-15 | Patient population: adult only, or also paediatric/neonatal? Pacemaker or ICD patients? | HR range up to 250 bpm (SyR-122), pacer rejection (SyR-120), bio-impedance contraindication (SyR-139, 140), temperature limits | Adult |
| OQ-16 | US: prescription (Rx) or over-the-counter? Lay patient only, or caregiver too? | SyR-177, usability user groups (SyR-148, 149) | Rx |
| OQ-17 | Rated maximum operating altitude | Clearance factor (SyR-043, 045, 047), pressure range (SyR-075) | 3000 m |
| OQ-18 | IEC 62304 software safety class | SyR-153; class C if alarm failure can contribute to death | C |
| OQ-19 | Internal power supply or external power supply (EPS)? Does the system connect to non-ME equipment (PC, charger) to form an ME system (IEC 60601-1 §16)? | SyR-008, energy regulation applicability (EU 2019/1782, US DOE), SIP/SOP isolation | Internal PSU, no ME system |
| OQ-20 | Does the system have a waveform display? | SyR-126 | TBD |
| OQ-21 | Essential performance list and acceptance limits; warm-up time from storage extremes | SyR-005, 077, all EMC SyR pass/fail criteria (SyR-111) | ECG reproduction, HR, alarms, temperature |
| OQ-22 | Buy and verify the standards: confirm every value and clause marked TBD-verify (IEC 60601-1 Tables 3, 4, 6, 12, 22-24, 29; IEC 60601-1-11 §4.2, §8.3, §10; IEC 60601-2-27 clause 201.12; ISO 80601-2-56 Ed 3; ISO 10993-1:2025), FDA recognition numbers and EN harmonization | All SyR with TBD-verify | n/a |
| OQ-23 | Mode of operation: continuous, or with a duty cycle? | SyR-003 | Continuous |
| OQ-24 | Battery replaceable by the user? Does the EU Batteries Regulation Art 11 medical-device derogation apply? | SyR-092, 093, 188 | TBD |

## 6 Open TBD items in requirement text

SyR-004, 037, 048, 052, 053, 054, 061, 066, 067, 068, 072, 077, 079, 080, 081, 083, 084, 085, 086, 088,
091, 113..126, 133, 134, 137, 138, 142, 145, 147, 151, 153, 180, 188 (46 requirements). Each is tracked
by an OQ above. se_check reports them as warnings.

## 7 Trace check result (se_check)

`python tools/se/se_check.py boards/med-200w`, 190 SyR:
- Requirement-quality lint: **0 errors**. 49 warnings: 46 TBD/TBD-verify markers, plus three defined
  terms the vague-word list flags ("electrical fast transients" SyR-104; alarm priorities "high/low" SyR-141).
- 257 errors "parent ... not found": **expected in phase 1**. Parents are standard clauses, not StR/SyR.
  They clear when StRs exist, or once se_check accepts standard-clause parents.
- 380 errors "not allocated" / "no entry in the VCRM": **expected**. `allocation.csv` and `vcrm.csv` are
  header-only templates (phase 2 / se-architecture and se-verification).
