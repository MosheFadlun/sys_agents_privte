# <product> — System Requirements Specification (SyRS)

| Field | Value |
|---|---|
| Document ID | <product>-SyRS |
| Revision / date | <rev> / <YYYY-MM-DD> |
| Status | Draft / In review (SRR) / Baselined |
| Phase | 1 = standards-derived · 2 = stakeholder/element-derived · combined |
| Author (agent) | se-requirements |
| Approved by (human) | ____ on ____ |

> Source of truth: `system-requirements.csv`. This document presents the same requirements grouped
> by section; every SyR appears in exactly one section (its `section` column). Do not edit
> requirement text here without editing the CSV.

---

## 1. Introduction
### 1.1 Purpose
<What this specification covers and who uses it.>
### 1.2 Scope
<System boundary: what is inside the system, what is outside (accessories, cloud, third-party
electrodes...). What this revision excludes.>
### 1.3 Definitions, acronyms and abbreviations
| Term | Meaning |
|---|---|
### 1.4 Referenced documents
| ID | Document | Edition | Use |
|---|---|---|---|
### 1.5 Requirement conventions
- One "shall" per requirement; "should" = goal, not verified; "will" = statement of fact.
- ID format `SyR-NNN`; IDs are never reused.
- Verification methods: I = Inspection, A = Analysis, D = Demonstration, T = Test.
- `TBD` = value unknown; `TBR` = value proposed, to be reviewed; `TBD-verify` = value from memory or a
  secondary source, to be checked against the purchased standard.
- Every requirement row: ID | Requirement | Type | Parent (StR / standard clause) | Verification | Rationale.

## 2. System description
### 2.1 Intended use and users
<Intended use, indications, patient population, operator profile — summary; the controlled text lives
in 10-regulatory/ when the product is a medical device.>
### 2.2 Use environment
<Home / professional facility / transport; climate; mains; lay or trained operator.>
### 2.3 System context and external interfaces (overview)
<Context diagram: users, patient, mains, accessories, other devices, networks.>
### 2.4 Operational modes and states
<Off, standby, charging, operating, alarm, service...>
### 2.5 Classification
| Item | Value | Source |
|---|---|---|
| Regulatory class (per market) | | |
| Electrical protection class / internally powered | | |
| Applied part type | | |
| IP rating | | |
| Mode of operation | | |
| Software safety class | | |
### 2.6 Assumptions and dependencies
| ID | Assumption | Affects | Open question |
|---|---|---|---|

## 3. Requirements
Each subsection holds one table:

| ID | Requirement | Type | Parent | Verification | Rationale |
|---|---|---|---|---|---|

### 3.1 Functional requirements
### 3.2 Performance and essential performance
### 3.3 User interface and controls (displays, indicators, buttons, audible signals)
### 3.4 External interfaces (connectors, communication, accessories, applied parts)
### 3.5 Power: mains supply
### 3.6 Power: battery and internal power source
### 3.7 Electrical safety (insulation, leakage, creepage/clearance, protective earth)
### 3.8 Patient protection and applied parts (patient currents, defibrillation, skin temperature)
### 3.9 Electromagnetic compatibility (emissions, immunity, mains harmonics/flicker)
### 3.10 Alarm system
### 3.11 Mechanical (size, mass, strength, drop, stability, moving parts, sharp edges)
### 3.12 Thermal (surface and part temperatures, heat dissipation)
### 3.13 Fire and hazardous materials (enclosure, flammability)
### 3.14 Environmental conditions (operating, storage, transport, altitude, ingress)
### 3.15 Usability and human factors
### 3.16 Software
### 3.17 Cybersecurity and data protection
### 3.18 Biocompatibility and materials (patient/operator contact)
### 3.19 Cleaning, disinfection and reprocessing
### 3.20 Reliability, service life and maintainability
### 3.21 Labels and markings
Everything physically marked on the product and its packaging. Instructions for use are in 3.22.
#### 3.21.1 Device markings (rating plate, model, serial, electrical ratings, classification symbols)
#### 3.21.2 Applied-part, connector and control markings
#### 3.21.3 Accessory and consumable markings (electrodes, cables, battery)
#### 3.21.4 Packaging labels (unit pack, shipping pack, transport and storage symbols, battery marks)
#### 3.21.5 UDI and traceability marking
#### 3.21.6 Symbols (ISO 15223-1, IEC 60417, ISO 7010) and legibility/durability of markings
### 3.22 Instructions for use and accompanying documents
Content and form of the information delivered with the product. Physical markings are in 3.21.
#### 3.22.1 Form, language and media (paper / electronic IFU, reading level for lay users)
#### 3.22.2 Intended use, contraindications, warnings and precautions
#### 3.22.3 Installation, set-up and connection to mains / other equipment
#### 3.22.4 Operation, alarms and troubleshooting
#### 3.22.5 Cleaning, maintenance, battery care and replacement
#### 3.22.6 Technical description (specifications, EMC tables, environmental limits, disposal)
#### 3.22.7 Quick-reference guide and service manual (if any)
### 3.23 Packaging, storage, transport and shipping
### 3.24 Regulatory and environmental compliance (market access, RoHS, REACH, WEEE, batteries)
### 3.25 Manufacturing, production test and service
### 3.26 Risk-management-derived requirements (risk controls from ISO 14971 analysis)

## 4. Verification
Summary of verification approach per section; per-requirement method in the tables above and full
plan in `08-verification/vcrm.csv`.
| Section | Main methods | Test lab / standard test | Notes |
|---|---|---|---|

## 5. Traceability
- Upward: SyR → StR (phase 2) or standard clause (phase 1).
- Downward: SyR → element (03-architecture/allocation.csv) → design → VCRM.
- `python tools/se/se_check.py boards/<name>` result at this revision: <errors / warnings>.

## 6. TBD / TBR list and open questions
| ID | Question | Affects (SyR) | Owner | Answer |
|---|---|---|---|---|

## 7. Change history
| Rev | Date | Change | By (agent / human) | Change record |
|---|---|---|---|---|
