# Tucker Power DSO Blueprint — OCR transcription

**Source:** user-provided *Tucker Power DSO Blueprint.pdf* (17-page image-only PDF; 22,173,833 bytes).
**Extraction method:** local rasterization at 65 DPI and Tesseract OCR. This is an OCR transcript, not a facsimile; diagrams, tables, fine print, and some words may be incomplete or misrecognized. The source PDF's SHA-256 is recorded in the source manifest. Do not treat OCR text as authoritative for numerical, contractual, safety, or legal decisions.

## Transcribed slide content

Shifting Customer Expectations & Active Prosumers
- Distributed Energy Resources (DERs)
- Energy independence
- Demand response
- Smart home integration

Rising State-Sponsored Threats
- Cyberattacks on OT/IT
- Physical security risks
- Supply-chain vulnerabilities
- Geopolitical instability

Electrification & Demand Growth
- EV adoption
- Heat pumps
- Data centers
- Industrial electrification

Climate Change & Extreme Weather
- Increased storm intensity
- Wildfire risk
- Extreme temperatures
- Flooding events

Aging Physical Assets & Capacity Limits
- Infrastructure degradation
- Grid congestion
- Replacement backlogs
- Transmission constraints

## The Total DSO Vision
Shift from a one-way power deliverer to a dynamic central orchestrator of local energy resources. Tucker Power is positioned as the interface for transmission markets and edge devices. The diagram contrasts a vertically integrated utility with a Total DSO coordinating residential facilities, EVs, battery storage, active prosumers/DERs, and wholesale transmission markets.

## Outgrowing the Legacy Outage Management System
The blueprint contrasts a legacy OMS that tracks customer outages and is primarily reactive with an integrated ADMS foundation described as highly scalable, capable of active field control, real-time visibility, cybersecurity enhancement, and improved resilience.

## The ADMS Capability Engine
Core modules identified:
- FLISR (fault location, isolation, and service restoration); the slide claims a 50% outage reduction on automated feeders.
- VVO (volt/VAR optimization).
- DERMS and distribution SCADA.

Vendor alignment:
- AspenTech — core ADMS/OMS.
- Sun-Net iTOA — switching and logging across transmission and distribution.
- AVEVA PI System — historian and operational traceability.
- MultiSpeak — interoperability is specified in the companion implementation specification.

## Strategic business case for ADMS
The slide identifies deferred substation/feeder upgrades, voltage management, fewer truck rolls, reduced overtime, improved safety, and cyber resilience as benefit drivers. The OCR does not recover reliable numeric values for the five-year implementation cost or quantified annual benefits; no ROI is inferred here.

## FAST-DERMS architecture
- Transactive energy and OpenADR 2.0 price signaling.
- Mapping substation resources to wholesale P-nodes.
- Flexible Resource Scheduler (FRS) at each substation for reliability-constrained economic dispatch.

## Behind-the-meter intelligence
- EnergyHub — orchestration of residential EVs, thermostats, and batteries into virtual power plants.
- Bidgely — AI-assisted load disaggregation from interval-meter data.

## Virtualizing the substation with SEAPATH
The blueprint contrasts single-purpose PMUs, PQMs, and DFRs with a software-defined LF Energy SEAPATH environment. It claims 60–70% lower hardware CAPEX and up to 70% less floor space using QMU 800 merging units on real-time Linux. These are proposal claims and require independent vendor and engineering validation.

## Next-generation SCADA selection
- Commercial path: GE Vernova iPower.
- Open-source path: JSON-SCADA.
- FledgePOWER is shown as an edge gateway / protocol translation component.

## Cloud and analytics
- AWS Direct Connect secure tunnel to the on-premises control room.
- PyPSA for optimization.
- OpenDSS for distribution simulation.
- The architecture depicts operational control remaining on-premises while selected analytics are cloud-hosted.

## NIST-aligned security posture
The blueprint organizes controls around Identify, Protect, Detect, Respond, and Recover. It mentions risk benchmarking, network segmentation, secure hypervisors, anomaly detection, GridEx exercises, and an incident-response playbook.

## National threat intelligence integration
- E-ISAC membership.
- CRISP participation.
- A slide references a Rural and Municipal Utility Advanced Cybersecurity Grant (RMUC); verify the exact current program name, eligibility, notice of funding opportunity, and status before including in a financing plan.

## Master technology stack
- Cloud & analytics: AWS IaaS, PyPSA, OpenDSS.
- DER management: FAST-DERMS, EnergyHub, Bidgely.
- Substation control: GE iPower / JSON-SCADA, FledgePOWER.
- Substation hardware: merging units and digital instrumentation.
- Cyber governance: NIST-aligned security posture.

## Phase 1 implementation and vendor board
OCR captures the following cost entries, but the slide context, currency, tax treatment, inclusions, and procurement basis are not visible enough to treat them as estimates or commitments:
- System Integration (SI): $4.25M.
- Mosaic: $3.54M — organizational change management and training.
- Cerium: $3.17M — foundational hardware and virtualized-environment licensing.
- Toba Consulting: $1.86M — ADMS program management.
The slide includes an action to confirm alignment before Phase 1 execution. All vendor names, scope, pricing, and availability require direct procurement verification.

## Engineering interpretation and limitations
This blueprint is a target architecture and vendor concept, not proof that any named product has been procured, installed, integrated, commissioned, or certified. Do not deploy cloud-hosted analytics as a protection/control dependency without hazard analysis, deterministic local protection, fail-safe states, OT segmentation, independent safety review, and applicable standards compliance. ADMS/DERMS control authority must be reconciled with utility legal authority, ISO/RTO rules, distribution operating limits, and customer consent.
