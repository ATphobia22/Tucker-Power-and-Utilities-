# Tucker Power Implementation Specification — extracted source text

> Verbatim text-layer extraction from the user-provided 17-page PDF. Original claims are preserved as source material and are not independently verified.

<PARSED TEXT FOR PAGE: 1 / 17>
Tucker Power: Modernization,
Architecture, and Software Standards
Specification
1. Executive Summary & Strategic Vision
As Tucker Power evolves to meet rapid grid modernization, decarbonization, and changing
consumer expectations, it must transition from a legacy one-way power delivery model into an
agile, secure, and data-driven Distribution System Operator (DSO). This specification outlines
the architectural blueprint, software stack, cloud integration patterns, and cybersecurity
safeguards necessary to achieve a world-class electric utility infrastructure.
2. Core Operational Brain: ADMS & System Integration
At the heart of Tucker Power’s control room operations is an advanced software ecosystem
centered around an Advanced Distribution Management System (ADMS), replacing legacy
standalone Outage Management Systems (OMS).
● ADMS Core Capabilities:
○ Fault Location, Isolation, and System Restoration (FLISR): Automatically
reroutes power and cuts customer outage numbers in half on automated feeders.
○ Volt/VAR Control and Optimization (VVO): Optimizes voltage profiles and
minimizes system losses.
○ Distribution Power Flow & State Estimation (DSSE): Provides real-time visibility
across all feeders and substations.
● Selected Software & Enterprise Stack:
○ ADMS / OMS Platform: AspenTech ADMS (supported by an experienced System
Integrator such as Toba Consulting for project management and deployment).
○ Switching & Logging (ORCAS): Sun-Net iTOA for specialized transmission and
distribution switching management and audit logs.
○ Data Historian: AVEVA PI System for high-frequency time-series data logging
across all substations and generation assets.
○ Interoperability: Integration powered by MultiSpeak standards to eliminate costly
custom point-to-point interface development between GIS, CIS, and AMI systems.
3. Distributed Energy Resource (DER) Management &
FAST-DERMS
To handle high penetrations of rooftop solar, BESS (Battery Energy Storage Systems), electric
vehicles (EVs), and flexible building loads, Tucker Power adopts the FAST-DERMS (Federated
Architecture for Secure and Transactive Distributed Energy Resource Management Solutions)
framework.
● Flexible Resource Scheduler (FRS):
<PARSED TEXT FOR PAGE: 2 / 17>
○ Deployed at the substation service-area level.
○ Executes stochastic multi-period optimal power flow to co-optimize downstream
DER flexibility.
○ Aggregates net load forecasts and flex offers for wholesale market bidding.
● FRS Coordinator & Total DSO Model:
○ The DSO maintains complete visibility and operational authority over the distribution
network, ensuring transmission-level interactions do not violate local thermal or
voltage constraints.
○ Complies with FERC Order 2222 by aggregating distributed resources cleanly at
the T&D interface pricing node (P-node).
● Transactive & Device Orchestration:
○ EnergyHub (Mercury): Utilized for residential device orchestration, managing
managed EV charging, smart thermostats, and water heaters.
○ OpenADR 2.0 / 3.0: Standards-based automated demand response signaling for
price- and reliability-based programs.
4. Substation Virtualization & Field Intelligence
Tucker Power is moving away from hardware-heavy, single-purpose substation relays and
meters toward software-defined architectures.
● Virtualization Platform: Implementation of the SEAPATH framework (from Linux
Foundation Energy) to run Virtualized Protection, Automation, and Control (VPAC)
applications on deterministic edge servers.
● Merging Units: High-resolution merging units (such as EcoPhi QMU 800 standards)
sampling up to 2 million samples/sec with IEEE 1588 / PTP time synchronization and
PRP redundancy.
● Substation SCADA & HMI: Deployment of GE Vernova iPower (or JSON-SCADA for
open-source high-tag-capacity environments supporting native IEC 61850) to provide
secure-by-design operator controls, interlocks, and single-line diagrams.
● Protocol Translation: Deployment of FledgePOWER at the substation edge to bridge
legacy protocols (IEC 104) with modern messaging protocols (IEC 61850, OPC UA,
TASE.2).
5. Cloud Computing Strategy & High-Performance
Analytics
To support complex optimization models without prohibitive on-premises capital expenses,
Tucker Power implements a hybrid cloud and high-performance computing (HPC) strategy.
● Cloud Infrastructure: Leveraging secure public cloud infrastructure (e.g., AWS/Azure
with dedicated private fiber connections like AWS Direct Connect / Azure ExpressRoute)
for non-critical, compute-intensive workloads.
● Power System Modeling:
○ PyPSA (Python for Power System Analysis): Used for advanced capacity
expansion, linear optimal power flow (LOPF), and sector-coupled decarbonization
pathway planning.
○ OpenDSS: Deployed via Python/COM interfaces for detailed distribution feeder
<PARSED TEXT FOR PAGE: 3 / 17>
analysis and PV integration impact studies.
● Software-Defined Power Meters: Integration of PowerAPI and SmartWatts for real-time
software container energy estimation and datacenter energy footprint tracking.
6. Cybersecurity and Compliance Framework
Given the increasing sophistication of cyber-physical threats to critical infrastructure, Tucker
Power establishes a defense-in-depth posture.
● NIST Cybersecurity Framework (CSF): Aligns all internal policies across the five core
functions: Identify, Protect, Detect, Respond, and Recover.
● Maturity Assessment: Regular self-evaluations and benchmarking using the Department
of Energy’s Cybersecurity Capability Maturity Model (C2M2) and Axio360 for Public
Power.
● Information Sharing & Threat Intelligence: Active membership in the E-ISAC and
participation in the Cybersecurity Risk Information Sharing Program (CRISP) for near
real-time threat indicator enrichment.
● Cyber Mutual Assistance (CMA): Enrolling in the Electricity Subsector Coordinating
Council (ESCC) CMA program to secure voluntary peer
● assistance during cyber emergencies.
1. Core Summary Matrix
Theme/Topic Key Concept Critical Takeaway
CenterPoint Proprietary
Software
No public open-source
codebase or GitHub projects
from CenterPoint Energy
Zero direct OSS from the
incumbent; competitors must
rely on external tools and
data access
Customer Data Access
(Texas)
Smart Meter Texas (SMT)
Usage History Inquiry API +
Green Button Connect My
Data (NAESB ESPI)
Authorized third parties
obtain 15-min interval kWh,
billing history; free for
registered TPSPs with
customer consent
Customer Data Access
(Indiana South/SIGECO)
Limited; My Account / CES
Online portals; no full Green
Button Connect My Data
Interval data available
primarily to C&I via
request/Letter of
Authorization; residential
limited to monthly; UHIT-style
access restricted
Partner/Field Integration Centerpoint Connect
Services API
(api-portal.centerpointconnect
.io)
Contractor/field-service
integrations only; gated, not
public developer access
<PARSED TEXT FOR PAGE: 4 / 17>
Public Rate/Tariff Data IURC filings (Indiana) and
PUCT tariffs (Texas); OpenEI
URDB aggregation
Official rate schedules, fixed
charges ($24.15 residential
electric in relevant periods),
riders, and adjustments
publicly filed and
downloadable
Open-Source Energy
Management Platforms
OpenEMS,
PyPSA/OpenDSS,
OpenSTEF,
SEAPATH/FledgePOWER
(LF Energy)
Full modular stacks for VPP
control, optimal power flow,
forecasting, substation
virtualization, and
multi-protocol gateways
usable by municipal/public
entities
Grid & Emissions Open Data PUDL, EIA Electricity Data
Browser, Electricity Maps,
Open Grid Emissions,
CommonGrid
Analysis-ready utility,
generation, emissions, and
territory boundary datasets
for modeling competitor costs
and arbitrage
Substation/Edge Automation LF Energy SEAPATH
(hypervisor), FledgePOWER
(gateway), CoMPAS
Production-grade open
virtualization and protocol
translation already deployed
by TSOs; directly supports
low-cost municipal grid
control
2. Essential Glossary
● Green Button Connect My Data: NAESB ESPI-standard OAuth API enabling
authorized third parties to retrieve customer interval energy usage data with consent.
● Smart Meter Texas (SMT) / UHIT: Consortium portal and Usage History Inquiry Tool
providing 15-minute interval data and billing history for ERCOT TDSPs including
CenterPoint Houston.
● SEAPATH: LF Energy open-source real-time hypervisor for virtualized protection,
automation, and control (vPAC) applications in digital substations.
● FledgePOWER: LF Energy multi-protocol gateway (based on Fledge/LF Edge) for
translating power-system protocols (including IEC 61850).
● OpenEMS: Modular open-source energy management system (Edge + Backend + UI)
for monitoring/controlling storage, renewables, EV chargers, and time-of-use tariffs.
● PyPSA: Python for Power System Analysis; open toolkit for linear optimal power flow,
capacity expansion, and fleet dispatch modeling (pairs with OpenDSS).
<PARSED TEXT FOR PAGE: 5 / 17>
● OpenSTEF: Open Short-Term Energy Forecasting library (LF Energy); model-agnostic
Python pipelines for probabilistic load/generation forecasts.
● PUDL: Public Utility Data Liberation Project; open pipeline that cleans and standardizes
U.S. EIA/FERC utility data into analysis-ready tables.
● IURC / 170 IAC 4-4.3: Indiana Utility Regulatory Commission rules governing distributed
generation interconnection levels, fees, and timelines for investor-owned utilities.
3. Formulas & Data Points
● CenterPoint residential electric fixed charge (documented March 2026 context):
$24.15/month mandatory.
● Typical residential bill impact from recent base-rate actions: +$26–$35/month (early
2026 phase); single-year surge examples reaching +$44/month (~25%).
● Effective volumetric rates referenced past ~17.89¢/kWh after fixed charges and riders.
● Natural-gas base commodity (Aug 2026 context): $0.89–$0.93/therm; GCA factors
previously $5.297–$5.560/Dth (late 2025).
● Proposed infrastructure revenue request scale: $1.237 billion (projected additional
~5.2% residential impact through 2027).
● Smart-meter granularity (Texas electric): 15-minute interval kWh, next-day availability via
SMT.
● Interconnection Level 1 (170 IAC 4-4.3): ≤25 kW inverter-based, zero application fee for
residential, 15 business-day completeness review.
● Hydro LCOE benchmark (document context for alternative generation):
$0.02–$0.10/kWh at ~$5,400/kW VLHT capital cost, 55–60% capacity factor.
● Federal program caps usable by public entities: USDA PACE up to $100 M/applicant
with 40–60% forgiveness; DOE GRIP up to $50 M/project (50% match).
4. The “So What?” Action Plan
● Register as authorized third-party (SMT TPSP or Green Button) to pull consent-based
interval data for enrolled customers; feed directly into OpenEMS Edge or OpenSTEF for
real-time VPP dispatch and bill-credit optimization.
● Ingest public IURC/PUCT tariff filings and PUDL/EIA datasets into PyPSA + OpenDSS
models to quantify exact cost differentials versus the incumbent’s fixed-charge + rider
structure and to size arbitrage windows.
<PARSED TEXT FOR PAGE: 6 / 17>
● Deploy SEAPATH + FledgePOWER on edge hardware for sub-millisecond islanding
control and protocol translation; eliminates vendor lock-in for municipal microgrids and
industrial co-generation wraps (e.g., SABIC-scale).
● Use Open Grid Emissions / Electricity Maps carbon-intensity feeds plus OpenSTEF
forecasts to schedule battery charge/discharge and hydro off-take for maximum MISO
wholesale arbitrage and lowest effective residential rates.
● Cross-reference CommonGrid territory boundaries and PUDL utility data with local
condemnation valuation models ($4,500/customer benchmark) to refine municipal
buyout CapEx and federal-grant eligibility scoring.
● Publish standardized Level-1/Level-2 interconnection payloads (UL 1741 / IEEE 1547
certified) via the public advocacy desk to force rapid processing under 170 IAC 4-4.3
while municipal opt-out proceeds.
● Layer HUD EPC / CDBG + USDA PACE / DOE GRIP financing on top of the
open-source stack so remaining CapEx is repaid solely from verified savings versus
CenterPoint wholesale mark-ups—zero taxpayer impact.
1. Core Summary Matrix
Theme/Topic Key Concept Critical Takeaway
Global Clean Tech Markets Clean energy technology
market value reached ~$1.2
trillion in 2025; projected to
double to ~$2 trillion by 2035
under current policies
Mass-manufactured
technologies (solar, batteries,
wind) now dominate growth;
public/municipal entities can
capture cost advantages
without proprietary lock-in
Electricity Demand Drivers Global demand growth
accelerating (3–3.8%
projected 2026–2027); data
centers, electrification, AI,
and cooling primary sources
Data-center load alone
reached 500 TWh (1.9%
global) in 2025 and is
forecast to more than double
by 2050, creating arbitrage
and firm-power opportunities
for flexible hydro/VPP assets
Solar Dominance Solar became the single
largest source of new
electricity supply growth;
LCOE $38–78/MWh vs. new
gas $48–109/MWh
Utility-scale solar is now the
cheapest bulk generation in
most markets; pairs with
storage for near-baseload
capability at competitive cost
Hydropower & Low-Head Modular, 3D-printed, and Retrofitting non-powered
<PARSED TEXT FOR PAGE: 7 / 17>
Innovation very-low-head turbines
reduce CAPEX up to 40%;
global pumped-storage
capacity surpassed 200 GW
dams (NPDs) and run-of-river
sites becomes economically
viable at scale; supports firm,
local baseload for municipal
systems
Open-Source & Digital Stacks OpenEMS, PyPSA,
OpenSTEF,
SEAPATH/FledgePOWER,
and related platforms enable
full VPP, forecasting, and
substation control
Municipal and public-power
entities achieve lower OpEx
and faster deployment by
avoiding vendor lock-in while
meeting cybersecurity and
interoperability standards
Investment & Geopolitics Record $2.3 trillion
energy-transition investment
in 2025; supply-chain
concentration and trade
frictions rising
Energy security now ranks as
the top innovation driver;
local generation + open
digital tools reduce exposure
to import price shocks and
foreign-entity rules
Economic Impact on Utilities Renewables overtook coal in
global electricity mix (33.8%
vs 33.0% in 2025);
electrotech displacing ~70%
of fossil imports potential
Public-power models that
combine low-head hydro,
solar off-take, and VPP
aggregation deliver structural
cost floors below regulated
IOU fixed-charge + rider
structures
2. Essential Glossary
● Electrotech: Collective term for solar PV, batteries, EVs, heat pumps, and related
efficient electrification technologies that are 3× more efficient than fossil systems and
exhibit ~20% cost decline per doubling of deployment.
● Very-Low-Head Turbine (VLHT) / Modular Hydropower: Turbine designs (bulb,
Kaplan, vortex, Archimedes screw, 3D-printed) optimized for heads <4.5–20 ft, enabling
economic conversion of existing non-powered dams and canals.
● Virtual Power Plant (VPP): Aggregated portfolio of distributed energy resources
(batteries, solar, flexible loads, industrial co-generation) dispatched as a single
controllable asset for wholesale markets and local reliability.
● Levelized Cost of Electricity (LCOE): Lifetime cost per MWh of a generation asset;
primary metric showing solar and hybrid hydro-storage undercutting new fossil plants.
● Energy Transition Index (ETI): World Economic Forum composite measuring progress
on sustainability, equity, and security; 2026 edition shows fragmentation driven by
geopolitics and rising demand.
<PARSED TEXT FOR PAGE: 8 / 17>
● SEAPATH / FledgePOWER: LF Energy open-source hypervisor and multi-protocol
gateway enabling virtualized protection/automation and interoperable edge control in
substations and microgrids.
● OpenEMS / OpenSTEF / PyPSA: Leading open-source platforms for real-time energy
management, short-term forecasting, and optimal power-flow modeling used by
municipal and research entities.
3. Formulas & Data Points
● Global clean-energy technology market value: ~$1.2 trillion (2025) → ~$2 trillion (2035,
Current Policies Scenario).
● Global energy-transition investment: record $2.3 trillion (2025); required ~$235 trillion
cumulative to 2050 under Net-Zero pathway.
● Solar LCOE (utility-scale, 2025–2026): $38–78/MWh; new natural-gas combined-cycle:
$48–109/MWh.
● Battery pack price trajectory: $118/kWh (2024) → $108/kWh (2025); four-hour storage
project costs fell 27% to $78/MWh benchmark.
● Data-center electricity: 500 TWh (1.9% global demand, 2025) → 1,114 TWh (3.6%,
2050).
● Global hydropower: 28 GW added in 2025 (including record 11.7 GW pumped storage);
total pumped-storage capacity >200 GW; pipeline 1,127 GW.
● Low-head / NPD CAPEX reduction potential via modular/3D-printed turbines: up to 40%
per kW; U.S. non-powered dam retrofit opportunity estimated at ~50,000 sites.
● Renewables share of global electricity: 33.8% (2025), first time exceeding coal (33.0%).
● Electrotech efficiency and learning rates: ~3× fossil-fuel systems; ~20% cost decline per
doubling of cumulative deployment.
● Projected global electricity demand growth: 3.6% (2026) and 3.8% (2027).
4. The “So What?” Action Plan
● Prioritize modular/VLHT and 3D-printed turbine packages for John T. Myers and regional
NPD retrofits to lock in $0.02–0.10/kWh LCOE baseload while federal PACE/GRIP
windows remain open.
● Integrate OpenEMS Edge + OpenSTEF forecasting + PyPSA dispatch immediately for
the 10 MW residential VPP and industrial co-generation wraps; quantify exact arbitrage
<PARSED TEXT FOR PAGE: 9 / 17>
versus CenterPoint fixed-charge + GCA structure.
● Secure Green Button / SMT interval data streams and feed them into open digital twins
to demonstrate real-time cost and reliability superiority under HEA 1002 performance
metrics.
● Model data-center and AI-driven load growth as firm offtake opportunity for hydro +
storage hybrids; position municipal utility as low-carbon, high-reliability supplier for
regional industrial and digital loads.
● Use public IURC/PUCT tariff filings + PUDL/EIA datasets inside PyPSA to publish
transparent side-by-side rate comparisons that undercut the incumbent’s $24.15 fixed
charge and projected 5.2% further increases.
● Layer HUD EPC / CDBG financing on top of open-source control stacks so residual
CapEx is repaid solely from verified operational savings, preserving zero taxpayer
impact and accelerating debt retirement.
● Track IEA/BNEF/Ember quarterly updates on battery and modular-hydro cost curves;
recalibrate municipal pro-forma and federal-grant applications quarterly to maintain
maximum forgiveness eligibility.
1. Core Summary Matrix
Theme/Topic Key Concept Critical Takeaway
Modular Hydropower Retrofit
Economics
Precast/modular
powerhouses + 3D-printed or
matrix turbines on existing
non-powered dams (NPDs)
CAPEX falls 40–60% versus
conventional cast-in-place;
target $2,100–$3,500/kW and
LCOE $0.05–$0.07/kWh
(greenfield); still lower when
civil infrastructure already
exists
NPD Resource Scale ~90,000 U.S. dams; <3%
powered; ~12 GW technical
potential at NPDs alone
Modular designs unlock tens
of thousands of sites
previously uneconomic;
lock-and-dam profiles (e.g.,
Ohio River) favor bulb/Kaplan
or modular matrix units
Construction & Risk
Reduction
Off-site fabrication, in-the-wet
assembly, minimal
cofferdams
Project timelines compressed
2–4× (6–12 months typical);
weather and labor risk
sharply reduced;
environmental footprint
minimized
<PARSED TEXT FOR PAGE: 10 / 17>
Virtual Power Plant
Aggregation
Software coordination of
residential batteries, solar,
flexible loads, and industrial
co-generation
Deployable in months; Brattle
estimates 60 GW U.S. VPPs
could save $15–35 billion in
capacity investment over a
decade versus conventional
assets
VPP Customer & System
Value
Performance payments + bill
credits + wholesale
capacity/ancillary services
Enrolled residential
participants routinely achieve
20–63% bill reductions;
aggregator-led models show
lower $/kW costs than
utility-owned storage
Hybrid Municipal Stack Low-head modular hydro
baseload + open-source VPP
dispatch
Creates firm, local, non-profit
power that undercuts IOU
fixed charges while capturing
federal forgiveness and
wholesale arbitrage
2. Essential Glossary
● Non-Powered Dam (NPD) Retrofit: Installation of generation equipment on an existing
dam or lock structure originally built for navigation, flood control, or water supply.
● Standard Modular Hydropower (SMH) / Precast Modular: Factory-built powerhouse
and turbine modules designed for rapid, standardized deployment with minimal
site-specific civil works.
● Very-Low-Head / Matrix Turbine: Compact turbine arrays (bulb, Kaplan, vortex,
Archimedes screw, or 3D-printed) optimized for heads below ~4.5–20 ft and for insertion
into existing spillways or lock chambers.
● Virtual Power Plant (VPP): Aggregated portfolio of distributed energy resources
controlled as a single dispatchable asset for peak shaving, capacity, and ancillary
services.
● Levelized Cost of Electricity (LCOE): Present-value lifetime cost divided by lifetime
energy production; primary metric for comparing modular hydro against solar, wind, and
gas.
● Aggregator-Led vs. Utility-Owned VPP: Third-party software platforms that enroll
customer-owned assets versus utility-owned and -controlled storage fleets; aggregator
models frequently show lower capital intensity.
3. Formulas & Data Points
● Modular/precast CAPEX targets: $2,124–$3,419/kW (documented project sites);
<PARSED TEXT FOR PAGE: 11 / 17>
conventional cast-in-place often >$5,000/kW.
● Observed CAPEX reduction via modular redesign: ~40% (example: $5,800/kW
conventional → $3,300/kW modular matrix at Coon Rapids-type sites).
● 3D-printed turbine potential: up to 40% lower cost per kW relative to traditional custom
fabrication.
● LCOE targets for modular hydro: $0.05–$0.07/kWh (greenfield); further reduction
expected at NPDs where civil works already exist; some advanced retrofit concepts
target ~$0.045/kWh.
● U.S. NPD technical potential: ~12 GW; total documented dams ~90,000 with <3%
currently generating.
● Average historical NPD ICC (updated Baseline Cost Model data): ~$5,048/kW (wide
range; high-head sites materially lower).
● VPP system-level savings: Brattle Group — 60 GW of VPPs could avoid $15–35 billion
in conventional capacity investment over 10 years.
● Residential VPP bill impact: 20–52% lower median bills for solar-plus-battery
households; 57–63% lower for VPP-enrolled participants (Australian regulator sample).
● Typical residential VPP performance payments (U.S. programs): $150–$1,300 per year
depending on battery size and event frequency; some utility programs offer ~$5,000
upfront incentives for 8 kW systems.
● Aggregator-led VPP capital intensity examples: ~$624/kW versus utility-owned storage
estimates near $2,150/kW in comparative filings.
4. The “So What?” Action Plan
● Commission site-specific modular CAPEX and LCOE runs for John T. Myers and
Newburgh lock-and-dam profiles using the latest ORNL Baseline Cost Model equations
and precast/matrix turbine quotes; target sub-$3,500/kW and sub-$0.07/kWh to lock
federal PACE Category II/III forgiveness.
● Specify factory-built modular powerhouses and 3D-printed or matrix low-head turbines to
eliminate conventional cofferdams, compress schedule to <12 months, and minimize
environmental review risk under America’s Water Infrastructure Act fast-track licensing.
● Deploy an open-source VPP (OpenEMS + OpenSTEF + PyPSA) as the immediate,
low-CapEx parallel path: enroll 1,302 Powerwall-class units (10 MW) while hydro
permitting proceeds; capture MISO capacity and energy arbitrage to repay private equity
within the documented net $7 M residual.
<PARSED TEXT FOR PAGE: 12 / 17>
● Stack performance payments, bill credits, and wholesale market revenues so residential
participants see 20–60% effective rate reductions while the municipal entity
demonstrates superior reliability metrics under HEA 1002.
● Use the hybrid hydro + VPP portfolio to publish transparent rate comparisons that
eliminate the $24.15 fixed charge and undercut projected IOU volumetric increases,
converting community pressure into formal IC § 8-1.5-2-7 ordinance support.
● Recalibrate both hydro and VPP pro-formas quarterly against ORNL cost-model updates
and Brattle/WoodMac VPP value stacks to maintain maximum federal grant eligibility
and shortest debt-retirement timeline.
1. Core Summary Matrix
Theme/Topic Key Concept Critical Takeaway
ORNL Baseline Cost Model
(BCM 2025)
Empirical parametric
equations for Initial Capital
Cost (ICC) and O&M across
six project categories,
including Non-Powered Dams
(NPD)
Log-log models driven by
capacity (P in MW) and
hydraulic head (H in ft);
average NPD ICC
~$5,048/kW (2020$);
high-head NPDs materially
lower; Excel tool available for
rapid site screening
BCM Structure & Limitations Separate sub-models for
NPD, NSD, Canal/Conduit,
PSH, Capacity Expansion,
Generator Rewind; O&M
equation based on FERC
Form 1
Site-specific conditions can
swing costs −50% to +100%;
model is for prefeasibility
only—detailed engineering
still required
Archimedes Screw Turbine
(AST)
Gravity-driven, fish-friendly
screw for ultra-low to low
heads (typically 1–5 m /
~3–16 ft)
Documented CAPEX range
$3,756–$7,995/kW (case
studies); modular installation
reduces civil works; efficiency
75–90% under optimal
conditions; mean national
installation cost ~$4,286/kW
AST at NPDs Viable at existing dams with
suitable flow and head;
CONUS screening identifies
dozens of sites
Mean capacity per viable
NPD ~49 kW (2024) rising to
~91 kW (2050); mean ROI
~10.5 years; mean
installation cost rises with
capacity but unit economics
remain stable
<PARSED TEXT FOR PAGE: 13 / 17>
Modular + AST Hybrid
Economics
Factory modules or screw
arrays inserted into existing
spillways/lock chambers
20–40% ICC reduction
versus conventional designs
demonstrated in
DOE-supported projects;
LCOE targets
$0.05–$0.07/kWh (or lower at
NPDs) become achievable
Actionable Municipal Path BCM screening →
AST/modular turbine
selection → open-source
VPP parallel track
Rapid cost ranking of Ohio
River lock-and-dam sites
followed by
federal-grant-ready pro-forma
and zero-taxpayer CapEx
strategy
2. Essential Glossary
● ORNL Baseline Cost Model (BCM / BCMH 2025): Oak Ridge National Laboratory
parametric cost-estimation tool updated with new data; provides ICC and O&M
equations for U.S. hydropower project types.
● Initial Capital Cost (ICC): Total installed capital cost before financing; primary output of
BCM equations, expressed in $/kW or aggregate dollars.
● Non-Powered Dam (NPD): Existing dam or lock structure not currently equipped for
generation; primary target for modular and AST retrofits.
● Archimedes Screw Turbine (AST): Inclined helical screw that converts the weight and
flow of water into rotational energy; operates efficiently at very low heads with minimal
environmental impact.
● Log-Log Specification: Statistical form used in BCM equations (cost = a × P^b × H^c)
that captures economies of scale and the inverse relationship between head and unit
cost.
● Reduced-Form / Reference-Site Model: Simplified ORNL approach that uses a small
set of detailed reference sites to generate rapid cost estimates for thousands of
candidate NPDs.
3. Formulas & Data Points
● Historical NPD ICC equation form (earlier BCM versions, 2014$): ICC = 11,489,245 ×
P^0.976 × H^(−0.240) (P in MW, H in ft); later updates retain the same functional form
with recalibrated coefficients and 2020$ base.
● Average NPD ICC (BCM 2025 data sample): ~$5,048/kW (range $398–$91,604/kW);
high-head NPDs cluster lower ($2,912–$5,821/kW interquartile).
<PARSED TEXT FOR PAGE: 14 / 17>
● Annual O&M (earlier form): 225,417 × P^0.547 (2014$); guidance to use the lesser of
modeled O&M or 2.5% of ICC.
● AST case-study CAPEX: Lodi, CA ≈ $3,756–$4,043/kW; Chouteau L&D, OK ≈
$4,816–$7,995/kW (capital) + $369/kW development.
● AST national average installation cost (screened NPDs): ~$4,286/kW (2020$).
● Mean viable AST NPD metrics (CONUS screening): 49 kW / $221k (2024) → 70 kW /
$313k (2037) → 91 kW / $410k (2050); mean ROI 10.5 years across horizons.
● Modular AST ICC reduction: 23.9% demonstrated in DOE FOA-supported Canyon Hydro
work; water-to-wire efficiency up to 82.3%.
● Typical AST efficiency band: 75–90% under design conditions; payback examples 8–11
years in water-utility settings.
● LCOE target band for modular/low-head systems: $0.05–$0.07/kWh (greenfield); further
reduction expected when civil works already exist at NPDs.
4. The “So What?” Action Plan
● Run the 2025 ORNL BCM Excel tool immediately on John T. Myers (river mile 846.0)
and Newburgh lock-and-dam profiles using measured head, estimated capacity, and
capacity factor to establish baseline ICC and O&M ranges.
● Overlay AST-specific unit costs ($3,800–$5,000/kW target) and modular powerhouse
quotes to quantify the 20–40% reduction versus pure BCM conventional assumptions;
lock the resulting LCOE into federal PACE Category II/III forgiveness calculations.
● Screen additional regional NPDs with the reduced-form ORNL equations to build a
ranked portfolio of secondary sites that can be phased after the primary Myers retrofit.
● Parallel-path a 10 MW residential + industrial VPP using OpenEMS so near-term cash
flow from MISO arbitrage and performance payments begins while FERC/USACE
permitting for the hydro assets proceeds.
● Package the BCM-derived CapEx, AST modular savings, and VPP net-present-value
stack into the HUD EPC / CDBG financing narrative so residual capital is repaid solely
from verified operational savings—zero local tax impact.
● Update the municipal ordinance packet and town-hall materials with the transparent
BCM + AST cost curves to demonstrate that public-power volumetric rates can be held
at or below 10¢/kWh while eliminating the $24.15 fixed charge.
<PARSED TEXT FOR PAGE: 15 / 17>
1. Core Summary Matrix
Theme/Topic Key Concept Critical Takeaway
ORNL Baseline Cost Model
(BCM 2025)
Empirical parametric
equations for Initial Capital
Cost (ICC) and O&M across
six project categories,
including Non-Powered Dams
(NPD)
Log-log models driven by
capacity (P in MW) and
hydraulic head (H in ft);
average NPD ICC
~$5,048/kW (2020$);
high-head NPDs materially
lower; Excel tool available for
rapid site screening
BCM Structure & Limitations Separate sub-models for
NPD, NSD, Canal/Conduit,
PSH, Capacity Expansion,
Generator Rewind; O&M
equation based on FERC
Form 1
Site-specific conditions can
swing costs −50% to +100%;
model is for prefeasibility
only—detailed engineering
still required
Archimedes Screw Turbine
(AST)
Gravity-driven, fish-friendly
screw for ultra-low to low
heads (typically 1–5 m /
~3–16 ft)
Documented CAPEX range
$3,756–$7,995/kW (case
studies); modular installation
reduces civil works; efficiency
75–90% under optimal
conditions; mean national
installation cost ~$4,286/kW
AST at NPDs Viable at existing dams with
suitable flow and head;
CONUS screening identifies
dozens of sites
Mean capacity per viable
NPD ~49 kW (2024) rising to
~91 kW (2050); mean ROI
~10.5 years; mean
installation cost rises with
capacity but unit economics
remain stable
Modular + AST Hybrid
Economics
Factory modules or screw
arrays inserted into existing
spillways/lock chambers
20–40% ICC reduction
versus conventional designs
demonstrated in
DOE-supported projects;
LCOE targets
$0.05–$0.07/kWh (or lower at
NPDs) become achievable
Actionable Municipal Path BCM screening →
AST/modular turbine
selection → open-source
VPP parallel track
Rapid cost ranking of Ohio
River lock-and-dam sites
followed by
federal-grant-ready pro-forma
<PARSED TEXT FOR PAGE: 16 / 17>
and zero-taxpayer CapEx
strategy
2. Essential Glossary
● ORNL Baseline Cost Model (BCM / BCMH 2025): Oak Ridge National Laboratory
parametric cost-estimation tool updated with new data; provides ICC and O&M
equations for U.S. hydropower project types.
● Initial Capital Cost (ICC): Total installed capital cost before financing; primary output of
BCM equations, expressed in $/kW or aggregate dollars.
● Non-Powered Dam (NPD): Existing dam or lock structure not currently equipped for
generation; primary target for modular and AST retrofits.
● Archimedes Screw Turbine (AST): Inclined helical screw that converts the weight and
flow of water into rotational energy; operates efficiently at very low heads with minimal
environmental impact.
● Log-Log Specification: Statistical form used in BCM equations (cost = a × P^b × H^c)
that captures economies of scale and the inverse relationship between head and unit
cost.
● Reduced-Form / Reference-Site Model: Simplified ORNL approach that uses a small
set of detailed reference sites to generate rapid cost estimates for thousands of
candidate NPDs.
3. Formulas & Data Points
● Historical NPD ICC equation form (earlier BCM versions, 2014$): ICC = 11,489,245 ×
P^0.976 × H^(−0.240) (P in MW, H in ft); later updates retain the same functional form
with recalibrated coefficients and 2020$ base.
● Average NPD ICC (BCM 2025 data sample): ~$5,048/kW (range $398–$91,604/kW);
high-head NPDs cluster lower ($2,912–$5,821/kW interquartile).
● Annual O&M (earlier form): 225,417 × P^0.547 (2014$); guidance to use the lesser of
modeled O&M or 2.5% of ICC.
● AST case-study CAPEX: Lodi, CA ≈ $3,756–$4,043/kW; Chouteau L&D, OK ≈
$4,816–$7,995/kW (capital) + $369/kW development.
● AST national average installation cost (screened NPDs): ~$4,286/kW (2020$).
● Mean viable AST NPD metrics (CONUS screening): 49 kW / $221k (2024) → 70 kW /
$313k (2037) → 91 kW / $410k (2050); mean ROI 10.5 years across horizons.
<PARSED TEXT FOR PAGE: 17 / 17>
● Modular AST ICC reduction: 23.9% demonstrated in DOE FOA-supported Canyon Hydro
work; water-to-wire efficiency up to 82.3%.
● Typical AST efficiency band: 75–90% under design conditions; payback examples 8–11
years in water-utility settings.
● LCOE target band for modular/low-head systems: $0.05–$0.07/kWh (greenfield); further
reduction expected when civil works already exist at NPDs.
4. The “So What?” Action Plan
● Run the 2025 ORNL BCM Excel tool immediately on John T. Myers (river mile 846.0)
and Newburgh lock-and-dam profiles using measured head, estimated capacity, and
capacity factor to establish baseline ICC and O&M ranges.
● Overlay AST-specific unit costs ($3,800–$5,000/kW target) and modular powerhouse
quotes to quantify the 20–40% reduction versus pure BCM conventional assumptions;
lock the resulting LCOE into federal PACE Category II/III forgiveness calculations.
● Screen additional regional NPDs with the reduced-form ORNL equations to build a
ranked portfolio of secondary sites that can be phased after the primary Myers retrofit.
● Parallel-path a 10 MW residential + industrial VPP using OpenEMS so near-term cash
flow from MISO arbitrage and performance payments begins while FERC/USACE
permitting for the hydro assets proceeds.
● Package the BCM-derived CapEx, AST modular savings, and VPP net-present-value
stack into the HUD EPC / CDBG financing narrative so residual capital is repaid solely
from verified operational savings—zero local tax impact.
● Update the municipal ordinance packet and town-hall materials with the transparent
BCM + AST cost curves to demonstrate that public-power volumetric rates can be held
at or below 10¢/kWh while eliminating the $24.15 fixed charge.