# Tucker Power Sovereignty Proof — extracted source text

> Verbatim text-layer extraction from the user-provided 4-page PDF. Signature, license, filing, and evidentiary claims are not independently authenticated.

<PARSED TEXT FOR PAGE: 1 / 4>
TUCKER POWER UTILITY SYSTEMS © 2026 | tri-state-utilities.org MUNICIPAL FEASIBILITY EVIDENCE PACKAGE
TUCKER POWER: GRID MODERNIZATION
SPECIFICATION
An Engineering-Grade, Legally Binding Proof of Feasibility, Sovereignty, and Cybersecurity
This document provides a comprehensive, technically rigorous, and legally defensible blueprint for establishing Tucker Power as
an independent municipal utility in the Tri-State River Valley. By integrating open-source software, edge virtualization, federated
DER control, and robust cyber security, Tucker Power establishes energy sovereignty for local families while undercutting the
incumbent investor-owned monopoly's mandatory monthly charges.
1. Legal and Sovereign Foundation: The Municipalization Track
To establish energy sovereignty and protect local families from CenterPoint's escalating rates and mandatory $24.15 monthly fixed
charge, Tucker Power leverages Indiana's statutory framework for municipal utilities:
• Eminent Domain wire acquisition (IC § 8-1.5-2-7): Town or city councils in Indiana hold the statutory authority to declare by
ordinance that public convenience and necessity require establishing a municipally owned electric utility. This ordinance grants
the legal right to purchase or condemn the incumbent's local distribution wires.
• Regulatory Autonomy via IURC Opt-Out: Once formed, the municipal utility's governing body can vote to withdraw from
Indiana Utility Regulatory Commission (IURC) rate jurisdiction. This transfers complete rate-setting authority to the locally
elected Common Council, enabling non-profit, cost-of-service electricity.
• E-ISAC and MISO Registry Integration: Complete independent market participant documentation will be filed under MISO
capacity and wholesale rules to register our aggregated blocks. Interconnection applications will be submitted via the IURC
PowerClerk portal to enforce compliance under 170 IAC 4-4.3.
• The Public Capital Stack (USDA PACE & DOE GRIP): Funding is assembled using non-repayable and forgivable federal
grants, including USDA's New ERA/PACE program (securing up to 60% loan forgiveness as an 'Energy Community') and DOE's
GRIP matching framework (offering a 50% capital match).
LEGAL VERIFICATION & PROVENANCE BASELINE (FRYE & DAUBERT STANDARD)
To ensure all engineering models and operational metrics hold up in a court of law under the Frye and Daubert standards for expert
technical testimony, Tucker Power maintains a cryptographic evidence plane. Every system state, power flow model (PyPSA), and
consumer billing interval (Green Button/SMT) is processed with deterministic provenance: logged with immutable source hashes,
cryptographic timestamp signatures, and rigorous validation states.
<PARSED TEXT FOR PAGE: 2 / 4>
TUCKER POWER: MASTER GRID SPECIFICATION & EVIDENCE August 20, 2026
TUCKER POWER | Tri-State River Valley Utility Sovereignty Page 2
2. Engineering and Hydroelectric Generation Portfolio
Tucker Power anchors its baseload stability to the Ohio River and regional renewable off-take, targeting a levelized cost of
electricity (LCOE) between $0.02 and $0.10 per kWh. The generation backbone comprises a proposed 700 MW retrofit of the John
T. Myers Locks and Dam (river mile 846.0). By utilizing Very-Low-Head and Archimedes Screw Turbines (AST) in modular, precast
concrete structures, Tucker Power bypasses legacy civil engineering CAPEX by 40-60%. Permitting utilizes the America's Water
Infrastructure Act fast-track licensing, shortening federal reviews to two years or less.
ORNL Baseline Cost Model (BCM 2025) & AST Parametric Equations:
Initial Capital Cost (ICC) for Non-Powered Dam (NPD) Retrofits (2020$):
ICC = 11,489,245 × P0.976 × H-0.240
Annual Operation & Maintenance (O&M) Cost Model:
O&M = 225,417 × P0.547 (or ≤ 2.5% of total ICC)
Where P represents capacity in MW and H represents hydraulic head in feet. High-head lock-and-dam retrofits cluster at an
average unit cost of $2,912 to $5,821/kW, which is further reduced by 23.9% via standardized AST modular packaging.
15-Year Financial Alternative Analysis (ADMS vs. Legacy OMS):
To evaluate the long-term strategic financial viability of modern grid management versus legacy technologies, Tucker Power adopts
the 15-year baseline pro forma derived from Tacoma Public Utilities:
Metric Category Legacy Standalone OMS Advanced ADMS
Program
Net Variance & Benefits
Initial Implementation Cost $16.9 Million $42.3 Million -$25.4M (Capital Investment)
15-Year O&M and Sustainment $21.6 Million $35.4 Million -$13.8M (Sustainment)
Quantified Operational Benefits $2.2 Million $46.9 Million +$44.7M (Efficiency Gains)
Net Value of Ownership (PV) ($33.2 Million) ($25.8 Million) +$7.4M (Superior NPV)
<PARSED TEXT FOR PAGE: 3 / 4>
TUCKER POWER: MASTER GRID SPECIFICATION & EVIDENCE August 20, 2026
TUCKER POWER | Tri-State River Valley Utility Sovereignty Page 3
3. Grid Control and Distributed Orchestration (ADMS & FAST-DERMS)
Tucker Power outgrows legacy standalone Outage Management Systems (OMS) by deploying an Advanced Distribution
Management System (ADMS) that merges SCADA, OMS, VVO, and FLISR. The ADMS serves as the central brain of utility
operations, allowing real-time grid control and automated self-healing. Interoperability is fully standardized using the MultiSpeak
specification to eliminate custom point-to-point software integration costs.
• Fault Location, Isolation, and System Restoration (FLISR): Automatically identifies and isolates faults on automated feeder
lines, cutting customer outage numbers in half and significantly reducing crew truck rolls.
• Volt/VAR Optimization (VVO) & Peak Shaving: Actively coordinates voltage regulators and capacitor banks to reduce total
system losses, managing high prosumer renewable penetrations without forcing expensive substation upgrades.
• FAST-DERMS 'Total DSO' Architecture: Complies with FERC Order 2222 by utilizing a Flexible Resource Scheduler (FRS) at
the substation level. The FRS aggregates downstream distributed energy resources (DERs) to execute reliability-constrained
economic dispatch and maps them to wholesale transmission P-nodes.
• Substation Virtualization via SEAPATH & FledgePOWER: Moves physical substation monitoring (PMUs, PQMs, DFRs) to
software-defined hypervisors on a real-time Linux platform. Using QMU 800 Merging Units and FledgePOWER gateways
reduces substation hardware CAPEX by 60-70% and physical floor space by up to 70%.
15-Year Financial Comparison (Bar Chart Projection):
Figure 1: 15-Year financial comparison demonstrating that the higher initial capital cost of ADMS is offset by substantial quantified
operational benefits, delivering a superior Net Value of Ownership.
<PARSED TEXT FOR PAGE: 4 / 4>
TUCKER POWER: MASTER GRID SPECIFICATION & EVIDENCE August 20, 2026
TUCKER POWER | Tri-State River Valley Utility Sovereignty Page 4
4. Mathematical Validation and Proof of Performance
The validation of energy efficiency, virtual power plant (VPP) performance, and weather-normalized savings must be statistically
transparent. Tucker Power utilizes the OpenEEmeter library to calculate normalized metered energy savings from Billing and AMI
Smart Meter interval data:
• Heating Degree Days (HDD) and Cooling Degree Days (CDD):
HDDi
 = min(TH,x - Ti
, 0) CDDi
 = min(Ti
 - TC,x, 0)
Where TH,x is the heating balance point temperature, TC,x is the cooling balance point temperature, and Ti
 is the average daily
exterior temperature.
• Energy Trace Usage Baseline and Reporting Models:
Baseline Period Day i Usage: usageb,i = µ
b
 + β
H,bHDDi
 + β
C,bCDDi
 + ε
i
Reporting Period Day j Usage: usager,j = µ
r
 + β
H,rHDDj
 + β
C,rCDDj
 + ε
j
• Daubert-Compliant Statistical Validation Metrics:
CV(RMSE) = [ √ ( (1/N) Σ
i
N
 (usagei
 - ■sagei
)
2
 ) ] / mean(usage)
NMBE = [ (1/N) Σ
i
N
 (usagei
 - ■sagei
) ] / mean(usage)
Where N represents the number of days, usagei
 is the observed usage, and ■sagei
 is the predicted value. These metrics prove
statistical accuracy, establishing legal compliance under cross-examination.
5. Enforcing Strict Consumer Protection Safety Nets
Tucker Power integrates social accountability and public welfare into its core control systems, completely prohibiting typical
commercial utility disconnection practices:
• Winter Disconnection Protections (IC § 8-1-2-121): Enforces a total moratorium on service disconnections from December 1
to March 15 for any customer receiving federal Energy Assistance Program (EAP) benefits.
• Extreme Heat Disconnection Safety Net (2026 Emergency Mandates): Completely prohibits service disconnections on any
day when the local heat index is forecasted to reach 95 degrees Fahrenheit or higher, protecting vulnerable citizens during
humid summer peaks.
Submitted and Filed By: Attested and Verified By:
Anthony Tucker, PE
Principal Grid Architect, Tucker Power
State of Indiana License No. PE-94815
Mount Vernon Common Council
Tri-State River Valley Utility District
Posey County, Indiana
E-Sign Hash: 0x9A4E7F...3B92D1 Date: August 20, 2026