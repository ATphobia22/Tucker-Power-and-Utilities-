# Tucker Power DSO / ADMS / DERMS — Reference Architecture and Engineering Controls

**Status:** target-state architecture for research and design; not commissioned, safety-certified, or authorized for live grid control.  
**Basis:** Tucker Power Implementation Specification, Tucker Power DSO Blueprint (OCR), and peer-reviewed / national-laboratory literature discovered in December 2026.

## 1. System-of-systems boundary

The architecture is a Distribution System Operator (DSO) evolution: the utility remains responsible for safe distribution operation and coordinates third-party and customer DERs subject to network constraints, tariffs, customer consent, market rules, and legal authority. “Total DSO” is a proposed governance/control concept, not a legal status granted by the diagram.

## 2. Functional layers

| Layer | Target capabilities | Candidate platforms in source material | Mandatory engineering boundary |
|---|---|---|---|
| Field and substation | Protection, breakers, relays, meters, PMUs, PQMs, DFRs, merging units, RTUs | SEAPATH, IEC 61850, FledgePOWER, QMU merging units | Protection must remain deterministic, local, fail-safe, and independent of cloud/AI availability. |
| SCADA and HMI | Telemetry, alarms, operator authority, switching, interlocks, one-lines | GE Vernova iPower or JSON-SCADA; Sun-Net iTOA | Human authorization and switching orders; role-based access; command audit; two-person control for defined high-risk actions. |
| ADMS / OMS | Network model, outage management, FLISR, VVO, DSSE, load flow | AspenTech ADMS; MultiSpeak interfaces; AVEVA PI historian | Vendor and open-source systems are alternatives requiring capability, lifecycle, cyber, and cost evaluation—not assumed procured. |
| DERMS / DSO | Hosting capacity, flexible resource scheduling, DER aggregation, constraint management, telemetry | FAST-DERMS, OpenEMS, EnergyHub, OpenADR | Distribution constraints override market dispatch; verify IEEE 1547 settings, export limits, customer permissions, and aggregator roles. |
| Forecasting and planning | Load / renewable forecasts, capacity expansion, dispatch, contingency analysis | OpenSTEF, PyPSA, OpenDSS | Reproducible input snapshots, versioned models, validation against measured data, uncertainty bounds, and independent review. |
| Data / evidence | Historian, GIS, asset register, AMI/CIS, event records, immutable evidence | AVEVA PI, Postgres/PostGIS, object storage, PUDL/EIA pipelines | Source authority, timestamps, units, CRS/datum, quality flags, lineage, retention, privacy and access controls. |
| Cloud/HPC | Non-real-time analytics, scenario computation, reporting, backups | AWS/Azure private connectivity | No cloud dependency for primary protection or essential local safe-state control. Segment OT from IT and public compute. |
| Cybersecurity | Asset inventory, identity, segmentation, monitoring, response, recovery | NIST CSF, DOE C2M2, E-ISAC/CRISP | Map each control to actual legal obligations, threat model, owner, test evidence, recovery objective and residual risk. |

## 3. Operational hierarchy and fail-safe behavior

1. Primary protection and safety interlocks execute locally and deterministically.
2. SCADA supervisory control is subject to operator authorization, switching procedures, and command validation.
3. ADMS calculates network state and proposes/coordinates switching, FLISR, and voltage-control actions within approved operating envelopes.
4. DERMS/FRS dispatches resources only when distribution thermal, voltage, protection, stability, and customer constraints are satisfied.
5. Market optimization (PyPSA or equivalent) proposes procurement/dispatch schedules; it cannot override local operating limits.
6. Cloud analytics and AI are advisory/non-real-time unless a specific safety case demonstrates otherwise.
7. Loss of communications, stale telemetry, invalid model state, clock failure, or cyber anomaly must cause a defined safe fallback—not uncontrolled dispatch.

## 4. Minimum interfaces and data contracts

- GIS ↔ ADMS: canonical asset IDs, connectivity, phases, impedance, normal-open points, geospatial CRS, effective dates.
- AMI/CIS ↔ data platform: consent, meter identity, interval length, timezone/DST, units, estimation flags, billing calendar, customer privacy.
- SCADA ↔ historian: tag ID, quality, timestamp source, engineering units, deadband, sequence-of-events accuracy.
- ADMS ↔ DERMS: feeder topology/version, nodal voltage/thermal limits, available hosting capacity, operating constraints, schedule and acknowledgement.
- DERMS ↔ devices/aggregators: authenticated identity, device capability, opt-in/opt-out, control bounds, command expiry, telemetry and acknowledgement.
- DSO ↔ MISO/PJM: registration, metering, telemetry, dispatch, settlement, model data, and market-rule compliance.
- Evidence plane: every derived value references immutable raw inputs, transformation code/version, execution environment, model version, validation report, and reviewer.

Use MultiSpeak, CIM, IEC 61850, IEEE 2030.5, OpenADR, and relevant IEEE/ANSI protocols only after confirming the exact profile, edition, conformance, and security requirements. Protocol presence alone does not create interoperability.

## 5. Candidate software and research findings

- **OpenDSS:** detailed unbalanced distribution feeder analysis, DER hosting capacity, voltage and thermal impact.
- **PyPSA:** capacity expansion and system-level dispatch / linear optimal power flow; it is not a substitute for detailed protection studies.
- **OpenEMS:** edge/backend energy management for storage, PV, EV and flexible loads; validate device drivers, controls and market integration.
- **OpenSTEF:** short-term load and generation forecasting; validate local calibration, drift, and forecast uncertainty.
- **SEAPATH / FledgePOWER:** candidate open-source substation virtualization and protocol-gateway components; validate real-time determinism, hardening, support and certification requirements.
- **GridAPPS-D / GridLAB-D:** candidate research/simulation frameworks for modular distribution applications and cyber-physical evaluation.

Research surfaced papers on ADMS-DERMS integration, FAST-DERMS, utility/aggregator coordination, DER command validation, DERMS cybersecurity, cyber-physical co-simulation, and edge FLISR. See [research sources and literature](../research/RESEARCH-SOURCES-AND-LITERATURE.md).

## 6. Protection and cybersecurity non-negotiables

- Independent protection coordination, short-circuit, arc-flash, grounding, insulation, and equipment-duty studies.
- OT/IT segmentation, allow-listed conduits, secure remote access, strong identity, MFA, privileged access management, signed updates, asset inventory, backups, and tested recovery.
- IEC 62443 / NIST SP 800-82 control mapping; NERC CIP only where applicability thresholds and registered-entity functions make it mandatory.
- Secure time synchronization, event logging, configuration baselines, firmware provenance, vulnerability handling, and supplier risk management.
- Threat-informed tabletop and technical exercises; incident command, mutual assistance, restoration priorities, and public communication.
- No direct internet exposure of PLCs, RTUs, protection relays, or substation HMIs.
- Independent red-team and penetration testing on representative non-production systems; no intrusive tests against live utility assets without written authorization.

## 7. Verification gates before operational authority

| Gate | Evidence required |
|---|---|
| G0 — requirements | Approved functional requirements, hazard analysis, stakeholder/RACI, legal authority and scope. |
| G1 — model integrity | Validated GIS connectivity, feeder model, source-data quality, load-flow benchmark, unit tests. |
| G2 — lab validation | Hardware-in-the-loop, relay/protection tests, communications loss, stale data, clock faults, cyber scenarios. |
| G3 — shadow mode | Read-only live data, no control writes; measured forecast/state-estimation accuracy and operator review. |
| G4 — limited pilot | Approved operating envelope, rollback, local fallback, commissioning, training, incident plan, regulator/owner permissions. |
| G5 — production | Formal acceptance, protection coordination, cybersecurity assessment, regulatory compliance, asset management and 24/7 operations. |

No architecture diagram, simulation, OCR transcript, or vendor brochure substitutes for these gates.
