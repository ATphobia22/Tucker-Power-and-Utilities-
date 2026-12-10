# Tucker Power — Research Sources, Standards, and Literature Register

**Snapshot:** 2026-12-09. Search sources: Exa, Firecrawl government index, Legal Data Hunter, alphaXiv, SciSpace, web search, and previously reviewed official IURC/OUCC/USACE/DOE/ORNL material.

## 1. Research workstreams

| Workstream | Research tools | Result |
|---|---|---|
| Public power law | Legal Data Hunter, Firecrawl gov, Exa | Official Indiana, Illinois and Kentucky code/regulator sources located; targeted LDH subdivision searches returned zero hits and are recorded as an index limitation. |
| Utility economics | Exa, IURC, OUCC, CenterPoint | Official 2026 bill survey, 2025 reliability report, CenterPoint 2025 IRP, rate case and tariff sources identified. |
| Hydropower | Exa, official Indiana 2024 Renewable Energy Resources Study, USACE, ORNL | Myers 115 MW and Newburgh 97 MW estimated potential; 700 MW claim in source documents is not supported by the cited state study. |
| Grid software | Exa, SciSpace, alphaXiv | ADMS/DERMS, FAST-DERMS, GridAPPS-D, OpenDSS, PyPSA, cyber-physical testing and DSO coordination literature identified. |
| Citation context | Scite | **Not completed:** Scite MCP requires a paid plan or active free trial. No Scite citation counts or supporting/contrasting classifications are claimed. |

## 2. Scholarly papers and research

### ADMS / DERMS / DSO coordination
- [Architectural Approaches for Integrating ADMS and DERMS: Challenges, Comparisons, and Real-World Use Cases (2025)](https://scispace.com/papers/architectural-approaches-for-integrating-scp-adms-scp-and-9pcgfj19l467) — relevant to integration architecture and utility use cases.
- [Integration of Utility DERMS and Aggregators for Evolving Distribution System Operators (2022)](https://scispace.com/papers/integration-of-utility-distributed-energy-resource-2mi2jocp) — discusses utility DERMS and aggregator coordination.
- [Federated Architecture for Secure and Transactive DERMS (FAST-DERMS, 2022)](https://scispace.com/papers/federated-architecture-for-secure-and-transactive-3h42r7x9) — system-level architecture for T&D grid services and DER aggregation.
- [Distribution System Congestion Management Under Various Utility-Aggregator Coordination Architectures (2026)](https://scispace.com/papers/distribution-system-congestion-management-under-various-bd6m03qal4wl) — compares minimal and total DSO architectures for congestion management.
- [GridAPPS-D Distributed App Architecture and API for Modular and Distributed Grid Operations](https://scispace.com/papers/gridapps-d-distributed-app-architecture-and-api-for-modular-249cdetmv4) — modular ADMS application APIs.
- [Voltage Regulation Performance Evaluation of DERMS via Advanced Hardware-in-the-Loop Simulation (2021)](https://scispace.com/papers/voltage-regulation-performance-evaluation-of-distributed-l742hflb6q) — HIL evaluation of coordinated ADMS/DERMS voltage regulation.

### DER cybersecurity and cyber-physical validation
- [Defense against Joint Poison and Evasion Attacks: A Case Study of DERMS (2024)](https://www.alphaxiv.org/abs/2405.02989) — DERMS communication and adversarial attack concerns.
- [Distributed Energy Resources Cybersecurity Outlook: Vulnerabilities, Attacks, Impacts, and Mitigations (2022)](https://www.alphaxiv.org/abs/2205.11171) — survey of DER cybersecurity.
- [Cybersecurity Analysis of Distribution Grid Operation with DERs via Co-Simulation (2020)](https://scispace.com/papers/cybersecurity-analysis-of-distribution-grid-operation-with-3tyevnvgdm) — combines communications and distribution-grid simulation.
- [Checking DER Commands Against Grid Context Catches Credentialed Attacks Static Checks Miss (2026)](https://www.alphaxiv.org/abs/2611.12703) — Argonne-authored work on physics/grid-context validation of DER commands.
- [A Distributed Edge FLISR Solution & Network Simulation Test Platform (2024)](https://www.alphaxiv.org/abs/2407.17497) — distribution automation and edge FLISR research.

### Hydropower / planning / simulation
- [Modeling Gaps in Hydropower Cascading System Models: A Systematic Review of Rule-Based Formulations (2026)](https://www.alphaxiv.org/abs/2604.21062) — hydropower operational-model limitations.
- [Autonomous Agents for Electricity-System Planning (2026)](https://www.alphaxiv.org/abs/2611.05911) — planning research; exploratory and not a substitute for validated optimization models.
- [Interactive Power Flow in the Browser (2026)](https://www.alphaxiv.org/abs/2610.01922) — browser-based interactive power-flow research.
- [Assessing Cyber Risks in Hydropower Systems Through HAZOP and Bow-Tie Analysis (2026)](https://www.alphaxiv.org/abs/2604.03994) — hydropower cyber-risk assessment approach.

Search discovery is not peer review, endorsement, or a quality guarantee. Verify publication venue, version, DOI, full text, methods, data, limitations, corrections/retractions, and independent replication before relying on a paper in a design or filing. AlphaXiv and SciSpace records are discovery metadata, not the source of regulatory authority.

## 3. Open-source software and standards to evaluate

| Component | Potential use | Verification needed |
|---|---|---|
| OpenDSS | Distribution load flow, time-series simulation, DER hosting capacity | Version, model fidelity, phase data, validation against field measurements. |
| PyPSA | System planning, dispatch, capacity expansion and LOPF | Network abstraction, temporal resolution, reserve/security constraints, unit commitment limitations. |
| OpenEMS | Edge energy management for batteries, PV, EV and flexible loads | Device driver maturity, command safety, telemetry, cyber posture, settlement integration. |
| OpenSTEF | Load/generation forecasting | Local forecast performance, drift, missing data and uncertainty. |
| SEAPATH / FledgePOWER | Virtualized substation compute and protocol translation | Determinism, hardening, supported hardware, IEC 61850 profiles, failover and vendor support. |
| GridAPPS-D / GridLAB-D | Distribution applications and research co-simulation | Maintainer activity, model integration and validation scope. |
| MultiSpeak / CIM / IEC 61850 / OpenADR | Utility interoperability | Exact edition/profile, conformance tests, semantic mapping and cybersecurity. |
| NIST CSF / SP 800-82 / DOE C2M2 | OT cybersecurity governance | Distinguish voluntary frameworks from mandatory standards and contractual duties. |

## 4. Official source catalogue

### Indiana utility and energy
- [IURC 2026 Residential Bill Survey](https://secure.in.gov/iurc/files/2026-Electric-Residential-Bill-Survey_Update_7.28.26.pdf)
- [IURC 2025 Electric Reliability Report](https://secure.in.gov/iurc/files/2025-Reliability-Report_Final_7.1.26.pdf)
- [IURC CenterPoint 2025 IRP documents](https://www.in.gov/iurc/energy-division/electricity-industry/integrated-resource-plans/)
- [OUCC CenterPoint Indiana South](https://www.in.gov/oucc/utility-information/utility-directory/centerpoint-energy-indiana-south/)
- [CenterPoint Indiana rates and tariffs](https://www.centerpointenergy.com/en-us/corporate/about-us/rates-and-tariffs?sa=IN)
- [Indiana 2024 Renewable Energy Resources Study](https://www.in.gov/nirpc/files/2024-Indiana-Renewable-Energy-Resources-Study.pdf)

### Federal / market / hydro
- [FERC hydropower](https://www.ferc.gov/industries-data/hydropower)
- [USACE water management data](https://water.usace.army.mil/)
- [ORNL Updated Baseline Cost Model for Hydropower (2025)](https://hydrosource.ornl.gov/data/datasets/updated-baseline-cost-model-for-hydropower-2025/)
- [MISO DER participation / Order 2222](https://www.misoenergy.org/markets-and-operations/markets/der/)
- [EIA Electricity Data Browser](https://www.eia.gov/electricity/data/browser/)
- [EIA Form 860](https://www.eia.gov/electricity/data/eia860/)
- [EIA Form 861](https://www.eia.gov/electricity/data/eia861/)
- [EIA Form 923](https://www.eia.gov/electricity/data/eia923/)

### Research and legal search limitations
- Exa used for multi-angle current-source discovery; source results were reviewed for issuing authority and relevance before inclusion.
- Firecrawl government search returned Illinois General Assembly, Kentucky statutes/administrative regulations, Kentucky PSC service-area map, and related official government records. Search snippets are leads; use the linked current primary text.
- Legal Data Hunter targeted searches for US-IN / US-IL / US-KY returned no indexed hits in this pass. This is not evidence of absence of law.
- Scite could not be used because the connected MCP requires a paid plan or active trial. Do not represent this bibliography as Scite-validated.

## 5. Research quality protocol

For each source, record: unique ID; publisher/issuer; title; URL; publication date; effective date; retrieval date/time; jurisdiction; docket/statute/report/page/table; source type; original artifact hash; excerpt; data fields; units; transformations; reviewer; verification status; and supersession/conflict links.

Use the following states:
- **PRIMARY-VERIFIED:** current authoritative primary source retrieved and provision checked.
- **SECONDARY-CORROBORATED:** secondary source consistent with primary material.
- **DISCOVERY-ONLY:** search result or abstract not yet checked in full.
- **PROJECT-ASSERTION:** claim appearing only in project/user documents.
- **DERIVED:** calculation with reproducible inputs and formula.
- **CONFLICTED:** materially inconsistent sources or assumptions.
- **UNVERIFIED:** evidence insufficient for the proposed conclusion.

A hash proves that a file has not changed relative to the hashed copy; it does not prove the truth of its contents or admissibility under Frye/Daubert.
