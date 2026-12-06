# -*- coding: utf-8 -*-
import os
import sys

from generate_all_subject_pdfs import build_subject_pdf

ewm_data = [
    {
        "unit_title": "UNIT - I: INTRODUCTION TO E-WASTE & MATERIAL RECOVERY",
        "syllabus": "E-waste composition & generation, Global context, Hazardous properties & pollutants, Impacts on human health & environment, Domestic disposal, Management principles, Material recovery technologies (mechanical processing, hydrometallurgical, pyrometallurgical), Occupational & environmental health perspectives in India.",
        "two_markers": [
            {
                "q": "Define E-Waste and list its primary hazardous chemical components.",
                "ans": "<b>E-Waste (Electronic Waste):</b> Refers to discarded, surplus, obsolete, or broken electrical and electronic equipment (EEE), including all components, subassemblies, and consumables at the time of disposal. Primary hazardous constituents include: <b>Lead (Pb)</b> in CRT funnels and solder, <b>Mercury (Hg)</b> in CCFL backlights and switches, <b>Cadmium (Cd)</b> in SMD chip resistors and Ni-Cd batteries, <b>Hexavalent Chromium ($Cr^{VI}$)</b> in corrosion-resistant coatings, and <b>Polybrominated Biphenyls/Diphenyl Ethers (PBB/PBDE)</b> flame retardants in plastics."
            },
            {
                "q": "What is the difference between Pyrometallurgical and Hydrometallurgical recovery of precious metals?",
                "ans": "• <b>Pyrometallurgical Processing:</b> Uses high-temperature smelting, incineration, and refining furnaces (&gt;1000°C) to melt and separate precious metals (gold, silver, copper); produces high energy consumption and emissions of toxic dioxins/furans.<br/>• <b>Hydrometallurgical Processing:</b> Employs chemical leaching solutions (e.g., cyanides, thiosulfates, sulfuric acid) followed by solvent extraction, precipitation, or electrodeposition at lower temperatures, achieving higher metal recovery selectivity with lower direct greenhouse gas emissions."
            },
            {
                "q": "Explain the major health risks faced by workers in the informal e-waste recycling sector in India.",
                "ans": "Informal recyclers (often women and children) work without PPE during open-air burning of PVC-insulated cables and manual acid bath leaching. This causes inhalation of neurotoxic fumes (lead, dioxins), leading to chronic respiratory diseases (silicosis, bronchitis), severe neurological damage, renal failure, DNA damage, and endocrine disruption."
            },
            {
                "q": "What are the core components of an integrated E-Waste Management system?",
                "ans": "1. <b>Source Segregation & Collection:</b> Dedicated domestic and institutional drop-off channels.<br/>2. <b>Take-back Systems:</b> Producer-operated logistics networks.<br/>3. <b>Safe Dismantling & Sorting:</b> Removal of toxic components (capacitors, batteries, mercury tubes).<br/>4. <b>Material Recovery:</b> Authorized, mechanized recycling facilities.<br/>5. <b>Safe Disposal:</b> Authorized Treatment, Storage, and Disposal Facilities (TSDF) for non-recyclable hazardous residues."
            }
        ],
        "five_markers": [
            {
                "q": "Detail the composition of E-waste and explain the technological steps involved in mechanical processing and resource recovery.",
                "sections": [
                    {
                        "heading": "Composition and Material Fractions of E-Waste",
                        "text": "Electronic waste constitutes a complex heterogeneous mixture consisting of both valuable engineering materials and dangerous toxic pollutants. A typical breakdown comprises: <b>Ferrous Metals (~50%)</b> (steel, iron cases), <b>Non-ferrous Metals (~13%)</b> (copper, aluminum, gold, silver, palladium), <b>Plastics (~21%)</b> (polycarbonate, ABS, polystyrene with brominated flame retardants), <b>Glass (~5%)</b> (CRT monitors, display panels), and <b>Other Materials (~11%)</b> (printed circuit boards, ceramics, rubber, chemical residues).",
                        "diagram": """Typical Composition:
  +-------------------------------------------------------------+
  |  Ferrous Metals: 50%    | Plastics: 21% | Non-ferrous: 13%  |
  +-------------------------------------------------------------+
  | Glass: 5% | Circuit Boards / Precious / Hazardous: 11%       |
  +-------------------------------------------------------------+"""
                    },
                    {
                        "heading": "Mechanical Processing & Separation Technology Chain",
                        "text": "Safe, mechanized recovery follows a standardized, automated flow designed to separate bulk materials without chemical pollution.",
                        "diagram": """ [Raw E-Waste] ---> [Decontamination & Manual Sorting] (Remove Batteries, CCFLs, Capacitors)
                                        |
                                        v
                               [Primary Shredder] (Low-speed rotary shears: 50-100 mm chunks)
                                        |
                                        v
                            [Magnetic Cross-Belt Separator] ===> [Ferrous Metals (Iron, Steel)]
                                        |
                                        v
                               [Secondary Granulator] (Fine grinding: < 5 mm granules)
                                        |
                                        v
                            [Eddy Current Separator (ECS)] ===> [Non-Ferrous Metals (Al, Cu)]
                                        |
                                        v
                              [Corona Electrostatic /]
                              [Density Air Separator ] ===> [Plastics / Fibers & High-Grade PCB Dust]"""
                    },
                    {
                        "heading": "Functional Operation of Mechanical Separators",
                        "text": "• <b>Manual Decontamination:</b> Essential first step removing hazardous sub-assemblies (mercury switches, lithium batteries, lead glass) preventing cross-contamination in shredders.<br/>• <b>Magnetic Separation:</b> Permanent high-gradient over-belt magnets extract all ferromagnetic metals.<br/>• <b>Eddy Current Separation (ECS):</b> Alternating high-frequency rotating magnetic drums induce circular eddy currents in conductive non-ferrous metals (copper, aluminum). The resulting repulsive Lorentz forces fling metallic particles forward, cleanly separating them from non-conductive plastics.<br/>• <b>Corona Electrostatic Separation:</b> High-voltage electrostatic drums separate pulverized PCB fractions into conductive copper/precious metal powders and non-conductive fiberglass-epoxy resins based on charge conductivity."
                    }
                ]
            },
            {
                "q": "Describe the toxic pollutants present in e-waste and analyze their detailed pathways and effects on human health and the surrounding environment.",
                "sections": [
                    {
                        "heading": "Major Toxic Pollutants & Their Equipment Sources",
                        "text": "1. <b>Lead ($Pb$):</b> Solders on PCBs, funnel glass in Cathode Ray Tubes (CRTs).<br/>2. <b>Cadmium ($Cd$):</b> Rechargeable Ni-Cd batteries, fluorescent coatings in CRTs, printed circuit chip resistors.<br/>3. <b>Mercury ($Hg$):</b> Cold Cathode Fluorescent Lamps (CCFL) in LCD monitors, flat-panel displays, relays.<br/>4. <b>Hexavalent Chromium ($Cr^{VI}$):</b> Anti-corrosive galvanized steel chassis treatments.<br/>5. <b>Brominated Flame Retardants (BFRs / PBDEs):</b> Polymer plastic casings for computers, monitors, connectors.",
                        "diagram": """Pollution Transport Pathways:
  [Informal Open Burning / Acid Leaching]
          |                                  |
          v                                  v
   [Atmospheric Air]                 [Soil & Groundwater]
   (Dioxins, Heavy Metal Dust)        (Leachate Plume: Pb, Cd, Hg)
          |                                  |
          v                                  v
   [Human Inhalation]                [Bioaccumulation in Food Chain]
          \\                                 /
           +-------------------------------+
                           |
                           v
              Severe Chronic Human Toxicity!"""
                    },
                    {
                        "heading": "Pathways of Environmental Degradation",
                        "text": "• <b>Soil Contamination:</b> Unlined open dumping allows rainwater leaching; toxic heavy metals infiltrate topsoil, binding to soil humic complexes and eradicating beneficial soil microflora.<br/>• <b>Groundwater Pollution:</b> Heavy acidic leachates ($pH &lt; 3$) migrate into water tables, poisoning surrounding agricultural tube-wells.<br/>• <b>Atmospheric Deposition:</b> Low-temperature combustion of PVC cables and brominated plastics produces polychlorinated dibenzo-p-dioxins (PCDDs) and polybrominated dibenzofurans (PBDFs), forming carcinogens that disperse across populated airsheds."
                    },
                    {
                        "heading": "Pathological Effects on Human Health",
                        "text": "• <i>Lead:</i> Crosses blood-brain barrier; disrupts central nervous system, causes severe IQ deficits in children, induces encephalopathy, anemia, and hypertension.<br/>• <i>Cadmium:</i> Severely nephrotoxic; accumulates in renal cortex causing proximal tubular dysfunction and osteomalacia ('Itai-Itai' disease / brittle bone fractures).<br/>• <i>Mercury:</i> Readily bio-methylates into methylmercury; causes Minamata-type neurological devastation, visual field constriction, paresthesia, and teratogenic fetal brain deformities."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - II: GLOBAL E-WASTE TRADE & ECONOMY",
        "syllabus": "E-waste hazardous on Global trade, Waste trading economics, Free trade agreements as waste trading conduits, Import of hazardous e-waste in India and legal positions, Organized vs Unorganized sector economics, Estimation & recycling patterns in Indian metropolitan cities.",
        "two_markers": [
            {
                "q": "What economic factors drive the transboundary movement of hazardous e-waste from developed to developing nations?",
                "ans": "1. <b>Labor & Environmental Arbitrage:</b> Processing e-waste in developed nations requires high compliance costs ($40-$60/monitor) due to stringent OSHA and EPA standards, whereas shipping to developing countries costs a fraction ($2-$5/unit) due to cheap manual labor.<br/>2. <b>Demand for Secondary Raw Materials:</b> Growing appetite for scrap copper, gold, and plastic polymers in rapidly industrializing economies."
            },
            {
                "q": "How do Free Trade Agreements (FTAs) sometimes act as channels for illicit e-waste dumping?",
                "ans": "FTAs lower import tariffs and reduce customs inspections on second-hand capital goods and refurbished electronics. Exporters exploit this loophole by disguising hazardous electronic scrap as 'usable second-hand computers for charitable donations' or 'mixed metal scrap,' circumventing international trade restrictions."
            },
            {
                "q": "Compare the Organized vs. Unorganized e-waste recycling sectors in India.",
                "ans": "The <b>Unorganized sector</b> handles 90-95% of India's e-waste via informal scrap networks (Kabadiwallahs, Seelampur, Mandoli), using hazardous manual dismantling, open burning, and cyanide leaching with zero PPE and high resource losses. The <b>Organized sector</b> comprises CPCB-authorized, environmentally controlled automated facilities with zero-discharge scrubbers and worker safety systems, operating at only 20-30% capacity due to collection bottlenecks."
            },
            {
                "q": "Name the top three e-waste generating metropolitan cities in India.",
                "ans": "1. <b>Mumbai</b> (highest generator, accounting for over 11% of India's total e-waste volume), followed by 2. <b>Delhi-NCR</b>, and 3. <b>Bengaluru</b> (the IT capital generating massive volumes of enterprise hardware)."
            }
        ],
        "five_markers": [
            {
                "q": "Analyze the operational and economic dynamics of the Organized versus Unorganized E-Waste recycling sectors in India.",
                "sections": [
                    {
                        "heading": "Structural Comparison of E-Waste Ecosystems",
                        "text": "India's e-waste processing landscape presents a sharp structural dichotomy between a massive, informal, unregulated sector and a technologically advanced, authorized formal industry.",
                        "diagram": """+------------------------------+----------------------------------+------------------------------------+
| Parameter                    | Unorganized (Informal) Sector    | Organized (Formal) Sector          |
+------------------------------+----------------------------------+------------------------------------+
| Market Share                 | Handles 90% - 95% of e-waste     | Handles only 5% - 10% of e-waste   |
| Collection Model             | Door-to-door (Kabadiwallahs),    | Institutional tenders, reverse-    |
|                              | cash-on-delivery, high flexibility| logistics drop points, formal EPR  |
| Technology Used              | Hammering, chiseling, open burning| Mechanized shredders, Eddy current |
|                              | acid bath leaching (cyanide/HNO3) | separators, air density tables     |
| Precious Metal Yield         | Low (~25-40%), rest lost in slag | High (>90% with zero emissions)    |
| Environmental Safety         | Toxic effluents dumped in rivers,| Zero-discharge plants, baghouse    |
|                              | toxic atmospheric dioxin release  | dust filters, wet scrubbers        |
| Worker Protection & Health   | Zero PPE, child labor prevalent, | Strict OSHA standards, industrial  |
|                              | high morbidity and poisoning     | respirators, medical tracking      |
+------------------------------+----------------------------------+------------------------------------+"""
                    },
                    {
                        "heading": "Economic Drivers Favoring the Informal Sector",
                        "text": "• <b>Immediate Cash Settlement:</b> Informal scrap buyers pay cash upfront to households and small businesses, whereas formal recyclers have formal invoicing, tax withholding, and delayed credit terms.<br/>• <b>Minimal Overhead & CAPEX:</b> Informal operations have zero capital investment in environmental scrubbers, effluent treatment plants (ETP), or worker safety equipment, allowing them to outbid authorized formal recyclers for bulk waste scrap auctions by 20% to 35%."
                    },
                    {
                        "heading": "Policy Bridging Strategies",
                        "text": "Government initiatives now focus on <b>Integration rather than criminalization</b>: formalizing Kabadiwallahs into recognized Producer Responsibility Organization (PRO) collection agents, ensuring informal networks handle dry collection and aggregation, while directing hazardous chemical dismantling and metal recovery strictly to state-of-the-art authorized industrial facilities."
                    }
                ]
            },
            {
                "q": "Evaluate the issues surrounding the Import of Hazardous E-Waste into India and explain India's regulatory stance.",
                "sections": [
                    {
                        "heading": "Historical Context & Transboundary Dumping",
                        "text": "Historically, developing countries including India became destinations for international e-waste shipments originating in North America and Western Europe. Hazardous electronic scrap was routinely misdeclared under Harmonized System (HS) codes as 'working second-hand electronics for charity' or 'metal scrap,' evading port inspections.",
                        "diagram": """Exporters (Developed Nations) =====[Misdeclared Manifest: "Used Computers"]====> Ports of Entry
                                                                                          |
                                  +-------------------------------------------------------+
                                  |
                                  v
              Customs Scrutiny & CPCB Enforcement Filter:
              |-- If Fully Functional & Tested ---> Permitted (Strict Bond Guarantee)
              +-- If Waste / Non-Functional    ---> BANNED: Forced Return to Origin Country!"""
                    },
                    {
                        "heading": "India's Regulatory Position (Foreign Trade Policy & E-Waste Rules)",
                        "text": "• <b>Complete Ban on Hazardous E-Waste Import:</b> Under the Hazardous and Other Wastes (Management & Transboundary Movement) Rules, the import of electronic waste for final disposal or direct recycling is <b>prohibited</b>.<br/>• <b>Strict Exemptions for Refurbishment:</b> Imports of electrical and electronic assemblies are permitted only for repair, refurbishment, or rental re-export, subject to prior technical clearance from the Ministry of Environment, Forest and Climate Change (MoEFCC) and Directorate General of Foreign Trade (DGFT).<br/>• <b>Mandatory Re-export Requirement:</b> Importers must provide bank guarantees and export back 100% of generated electronic waste within one year to prevent domestic dumping."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - III: E-WASTE CONTROL MEASURES & EXTENDED PRODUCER RESPONSIBILITY (EPR)",
        "syllabus": "Need for stringent health safeguards and environmental laws in India, Extended Producer Responsibility (EPR), Import permissions, Producer-Public-Government cooperation, Administrative & Engineering controls, Regulatory monitoring, Reduction of waste at source.",
        "two_markers": [
            {
                "q": "Define Extended Producer Responsibility (EPR) in the context of E-Waste management.",
                "ans": "<b>Extended Producer Responsibility (EPR):</b> An environmental policy approach placing financial and physical responsibility on the <b>manufacturer/brand producer</b> of electrical and electronic equipment throughout the entire product life cycle, especially for take-back, collection, channelization, and environmentally sound recycling at the end of product life."
            },
            {
                "q": "Differentiate between Administrative Controls and Engineering Controls in e-waste processing.",
                "ans": "• <b>Engineering Controls:</b> Physical hardware modifications that eliminate or isolate hazards at the source (e.g., automated shredders with localized negative-pressure dust extraction hoods, wet scrubbers, HEPA filters, enclosed glove-boxes).<br/>• <b>Administrative Controls:</b> Policies, rules, and schedules that reduce hazard exposure (e.g., standard operating procedures, worker job rotation, strict training schedules, mandatory personal protective equipment (PPE) enforcement)."
            },
            {
                "q": "What is a Producer Responsibility Organization (PRO)?",
                "ans": "A <b>PRO</b> is a third-party collective entity authorized by the Central Pollution Control Board (CPCB) that electronic equipment manufacturers hire to meet their mandatory EPR collection targets, manage reverse logistics, operate collection drop centers, and ensure compliant processing at authorized recycling facilities."
            },
            {
                "q": "State two key strategies for E-Waste reduction at source (Design for Environment).",
                "ans": "1. <b>Modular Product Design:</b> Designing easily upgradable, disassemblable electronic components (e.g., standardized screws, modular battery slots) to extend product operating lifespan.<br/>2. <b>Toxic Material Substitution:</b> Replacing toxic heavy metals with benign alternatives (e.g., lead-free solders using Sn-Ag-Cu alloys, halogen-free PCB laminates)."
            }
        ],
        "five_markers": [
            {
                "q": "Explain the concept, mechanism, and implementation framework of Extended Producer Responsibility (EPR) under Indian Environmental Law.",
                "sections": [
                    {
                        "heading": "Conceptual Definition & Core Objectives",
                        "text": "Extended Producer Responsibility (EPR) shifts end-of-life waste management costs from local municipal bodies to the original manufacturers. Based on the <b>Polluter Pays Principle</b>, it incentivizes hardware manufacturers to design green, durable, and recyclable electronics.",
                        "diagram": """   [Brand Producers / Importers]
                 |
                 +-----> Sets Up: Reverse Logistics / PROs / Buy-Back Centers
                 |
   [Consumer Market (EEE Users)] ===> [Old Device Dropped] ===> [CPCB Portal: EPR Credit Audit]
                                                                        |
                                                                        v
                                                         [Authorized Recyclers / TSDF]"""
                    },
                    {
                        "heading": "Operational Mechanism of EPR",
                        "text": "1. <b>Registration on Centralized CPCB Portal:</b> All producers, manufacturers, refurbishers, and recyclers must register online with the Central Pollution Control Board.<br/>2. <b>EPR Target Determination:</b> Mandatory collection targets are assigned dynamically based on product sales volume from previous years and the average lifespan of the equipment category (typically 60% to 80% take-back targets).<br/>3. <b>Take-back Systems:</b> Producers establish buy-back schemes, exchange offers, deposit-refund systems, and collection kiosks.<br/>4. <b>EPR Certificate Trading:</b> Formal recyclers generate digital EPR certificates on the CPCB portal upon environmentally sound processing. Producers purchase these certificates to prove regulatory compliance."
                    },
                    {
                        "heading": "Enforcement and Penalties",
                        "text": "Producers failing to fulfill annual EPR targets face substantial <b>Environmental Compensation (EC)</b> fines levied by the CPCB. Paying fines does not discharge the producer from pending take-back obligations, which are carried over to subsequent financial years."
                    }
                ]
            },
            {
                "q": "Discuss the Hierarchy of E-Waste Control Measures with special emphasis on Reduction at Source and Engineering Controls.",
                "sections": [
                    {
                        "heading": "Integrated Waste Management Hierarchy",
                        "text": "The management of electronic waste follows the classic environmental hierarchy: <b>Prevention / Reduction at Source &gt; Reuse &gt; Recycling &gt; Energy Recovery &gt; Safe Disposal in Landfills</b>.",
                        "diagram": """             /\\
            /  \\     1. Reduction at Source (Eco-Design, RoHS, Dematerialization)  [MOST PREFERRED]
           /----\\
          /      \\    2. Reuse & Refurbishment (Second-life usage, modular repair)
         /--------\\
        /          \\   3. Recycling & Recovery (Mechanized separation of metals & plastics)
       /------------\\
      /              \\  4. Disposal in TSDF Engineered Landfills                 [LEAST PREFERRED]
     +----------------+"""
                    },
                    {
                        "heading": "1. Reduction at Source (Design for Environment - DfE)",
                        "text": "• <i>Dematerialization:</i> Reducing total weight, component counts, and raw material volume per device.<br/>• <i>Modular Architecture:</i> Designing products with replaceable standardized modules (e.g., Fairphone concept) to simplify upgrades without replacing whole units.<br/>• <i>RoHS Compliance:</i> Eliminating lead, mercury, and halogenated flame retardants during product engineering."
                    },
                    {
                        "heading": "2. Engineering Controls in Processing Facilities",
                        "text": "• <b>Local Exhaust Ventilation (LEV):</b> Installing negative-pressure capture hoods directly over shredders and solder-dismantling tables to capture toxic emissions before dispersion into worker zones.<br/>• <b>Wet Scrubber Systems:</b> Acidic gas scrubbers neutralizing noxious sulfur dioxide and nitric fumes during hydrometallurgical processing.<br/>• <b>HEPA & Activated Carbon Filtration:</b> Trapping sub-micron heavy metal aerosols and volatile organic compounds (VOCs)."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - IV: E-WASTE LEGISLATION IN INDIA & TSDFs",
        "syllabus": "E-waste (Management and Handling) Rules 2011, E-Waste (Management) Rules 2016 and subsequent amendments, Salient features and implications, Government assistance for Treatment, Storage, and Disposal Facilities (TSDFs).",
        "two_markers": [
            {
                "q": "Highlight two critical advancements introduced in the E-Waste Rules 2016 over the 2011 Rules.",
                "ans": "1. <b>Expansion of Scope:</b> The 2016 Rules brought Compact Fluorescent Lamps (CFLs), other mercury-containing lamps, and individual component manufacturers under regulation, which were excluded in 2011.<br/>2. <b>Mandatory Pan-India EPR Targets:</b> Introduced legally binding, phase-wise EPR collection targets (starting at 30% and scaling to 70%-80%) under direct central oversight of CPCB, replacing the ambiguous state-level guidelines of 2011."
            },
            {
                "q": "What is a TSDF and what is its role in hazardous e-waste management?",
                "ans": "<b>TSDF (Treatment, Storage, and Disposal Facility):</b> A designated, engineered facility with secured hazardous waste landfills, stabilization/solidification units, and high-temperature incinerators designed to handle non-recyclable, highly toxic e-waste residues (e.g., leaded CRT glass slag, heavy metal sludges) to prevent environmental contamination."
            },
            {
                "q": "What does 'Deposit Refund Scheme' (DRS) mean under Indian E-Waste regulations?",
                "ans": "A market-based take-back mechanism where the producer charges a nominal additional deposit at the time of product sale, which is refunded to the consumer along with interest when the obsolete device is returned to an authorized collection point at the end of its life."
            },
            {
                "q": "What financial or infrastructure assistance does the Government provide for setting up TSDFs?",
                "ans": "Under Ministry of Environment schemes, the Central and State Governments provide <b>capital subsidies (up to 25% to 50% of project cost)</b>, concessional industrial land allocation, customs duty exemptions on specialized imported recycling machinery, and viability gap funding."
            }
        ],
        "five_markers": [
            {
                "q": "Examine the salient features, responsibilities of stakeholders, and implications of the E-Waste (Management) Rules, 2016.",
                "sections": [
                    {
                        "heading": "Evolution and Regulatory Framework",
                        "text": "The Ministry of Environment, Forest and Climate Change (MoEFCC) notified the E-Waste (Management) Rules in 2016, superseding the 2011 framework to enforce strict collection targets and close legal loopholes.",
                        "diagram": """Key Pillars of E-Waste Rules 2016:
  |-- 1. Expanded Scope (CFL lamps, electrical components, and consumables included)
  |-- 2. Single-Window Pan-India EPR Authorization via Central CPCB
  |-- 3. Phase-wise Mandatory Collection Targets (30% in Year 1 scaling up to 70-80%)
  |-- 4. Introduction of PROs & Deposit Refund Schemes (DRS)
  +-- 5. Stringent RoHS Compliance Verification with Market Random Sampling"""
                    },
                    {
                        "heading": "Stakeholder Roles and Responsibilities",
                        "text": "• <b>Producers:</b> Must secure Pan-India EPR authorization from CPCB, implement reverse logistics, meet assigned annual collection targets, and run public awareness campaigns.<br/>• <b>Bulk Consumers:</b> Commercial entities, educational institutions, and government departments must maintain detailed inventory records of generated e-waste and transfer it <i>only</i> to authorized collection centers/recyclers.<br/>• <b>State Pollution Control Boards (SPCBs):</b> Responsible for auditing, monitoring dismantling and recycling facilities, ensuring worker safety compliance, and taking enforcement actions against non-compliant entities.<br/>• <b>Recyclers & Dismantlers:</b> Must operate in dedicated industrial zones with automated processing equipment, ensure zero unmitigated gaseous emissions, and transfer toxic residues to TSDFs."
                    },
                    {
                        "heading": "Key Implications",
                        "text": "The rules stimulated investments in formal recycling infrastructure across India and established a traceable audit trail, reducing informal open burning in metropolitan areas."
                    }
                ]
            },
            {
                "q": "Explain the architecture, design criteria, and operational mechanisms of an engineered Treatment, Storage, and Disposal Facility (TSDF) for hazardous waste.",
                "sections": [
                    {
                        "heading": "Purpose of TSDF Infrastructure",
                        "text": "A Treatment, Storage, and Disposal Facility (TSDF) provides integrated handling for hazardous industrial wastes that cannot be recycled further, preventing long-term contaminant migration into local environments.",
                        "diagram": """ [Hazardous Residues / Sludges / Toxic Slag]
                            |
                            v
              [Comprehensive Lab Characterization]
                            |
           +----------------+----------------+
           |                                 |
   [Organic / Combustible]           [Heavy Metal Sludges / CRT Glass]
           |                                 |
           v                                 v
   [Hazardous Incinerator]           [Stabilization / Solidification Unit]
   (Dual Chamber: 1100 deg C)        (Mix with Portland Cement, Lime, Silicates)
           |                                 |
           +----------------+----------------+
                            |
                            v
             [Secured Engineered Landfill (SLF)]
             (Double Composite HDPE Liner + Leachate Extraction)"""
                    },
                    {
                        "heading": "Engineered Multi-Barrier Landfill Architecture",
                        "text": "• <b>Top Protective Vegetative Layer:</b> Native grasses over fertile topsoil to shed rainfall and minimize percolation.<br/>• <b>Impermeable Capping Barrier:</b> Compacted clay layer and high-density polyethylene (HDPE) geomembrane sheet.<br/>• <b>Waste Cell:</b> Solidified and non-leaching stabilized waste matrix.<br/>• <b>Leachate Collection System:</b> Perforated HDPE pipes bedded in clean graded gravel beds sloped to sump wells for wastewater treatment.<br/>• <b>Double Composite Bottom Liner:</b> Primary 1.5 mm HDPE liner + secondary geosynthetic clay liner overlying compacted clay foundation, ensuring zero leakage into underlying aquifers."
                    }
                ]
            }
        ]
    },
    {
        "unit_title": "UNIT - V: INTERNATIONAL E-WASTE CONVENTIONS & EU DIRECTIVES",
        "syllabus": "The Basel Convention, The Bamako Convention, The Rotterdam Convention, Waste Electrical and Electronic Equipment (WEEE) Directive in the European Union, Restrictions of Hazardous Substances (RoHS) Directive.",
        "two_markers": [
            {
                "q": "State the core objective of the Basel Convention (1989) on Transboundary Hazardous Waste.",
                "ans": "The <b>Basel Convention</b> controls and restricts the transboundary movements of hazardous wastes (including hazardous e-waste), requiring <b>Prior Informed Consent (PIC)</b> before export, banning illegal toxic waste dumping from OECD developed nations to developing non-OECD countries, and mandating that wastes be managed as close as possible to their point of generation."
            },
            {
                "q": "Why was the Bamako Convention established by African nations in response to the Basel Convention?",
                "ans": "African nations considered the original Basel Convention insufficient because it permitted transboundary movements under bilateral agreements and failed to enforce a complete ban on toxic imports. The <b>Bamako Convention (1991)</b> imposed an <b>absolute, unconditional prohibition</b> on the import of all hazardous and radioactive wastes into the African continent."
            },
            {
                "q": "What is the Prior Informed Consent (PIC) procedure under the Rotterdam Convention?",
                "ans": "The Rotterdam Convention's <b>PIC procedure</b> requires that international shipments of listed hazardous chemicals and pesticides cannot occur without the formal prior consent and written agreement of the importing nation after full safety and risk disclosures."
            },
            {
                "q": "List the six original hazardous substances restricted by the EU RoHS Directive.",
                "ans": "1. <b>Lead (Pb)</b> (&lt;0.1%), 2. <b>Mercury (Hg)</b> (&lt;0.1%), 3. <b>Cadmium (Cd)</b> (&lt;0.01%), 4. <b>Hexavalent Chromium ($Cr^{VI}$)</b> (&lt;0.1%), 5. <b>Polybrominated Biphenyls (PBB)</b> (&lt;0.1%), and 6. <b>Polybrominated Diphenyl Ethers (PBDE)</b> (&lt;0.1%) by weight in homogeneous materials."
            }
        ],
        "five_markers": [
            {
                "q": "Compare the European Union's WEEE Directive and RoHS Directive with respect to their objectives, mechanisms, and industrial impacts.",
                "sections": [
                    {
                        "heading": "Complementary Nature of WEEE and RoHS Directives",
                        "text": "The European Union introduced the WEEE (Waste Electrical and Electronic Equipment) Directive (2002/96/EC) and the RoHS (Restriction of Hazardous Substances) Directive (2002/95/EC) as complementary regulations tackling both ends of the electronic product life cycle.",
                        "diagram": """             [ ELECTRONIC PRODUCT LIFE CYCLE ]
                            |
    ========================+========================
    |                                               |
    v                                               v
[FRONT-END: RoHS DIRECTIVE]             [BACK-END: WEEE DIRECTIVE]
- Restricts 6-10 toxic substances      - Mandates collection and recycling
- Forces lead-free, green materials     - Requires product recovery targets
- Applied during manufacturing          - Producer pays for waste take-back
- Regulates homogeneous materials       - Marked with 'Crossed-out Wheelie Bin'"""
                    },
                    {
                        "heading": "Detailed Structural Comparison",
                        "text": "• <b>Objectives:</b> RoHS tackles toxic hazards at the front-end before manufacturing begins, whereas WEEE handles the back-end waste management stream after products are discarded.<br/>• <b>Compliance Thresholds:</b> RoHS enforces strict parts-per-million (ppm) material thresholds (e.g., max 1000 ppm for Lead, max 100 ppm for Cadmium). WEEE sets collection targets (e.g., minimum 65% of average weight of EEE placed on market) and recovery rates (75%-85% material recycling).<br/>• <b>Consumer Visibility:</b> WEEE mandates the ubiquitous <b>Crossed-Out Wheelie Bin Symbol</b> on all hardware, instructing users not to discard appliances into municipal trash bins."
                    },
                    {
                        "heading": "Global Ripple Effect",
                        "text": "RoHS and WEEE drove global supply chain changes. Non-European manufacturers, including those in India, the US, and China, redesigned their manufacturing processes to meet these standards in order to maintain access to the European Single Market."
                    }
                ]
            },
            {
                "q": "Analyze the international legal frameworks governing transboundary hazardous waste: The Basel Convention, Bamako Convention, and Rotterdam Convention.",
                "sections": [
                    {
                        "heading": "International Treaty Comparison",
                        "text": "Global environmental governance relies on three international treaties to prevent developing nations from becoming dumping grounds for industrial wastes.",
                        "diagram": """+--------------------+--------------------------------+--------------------------------------+
| International Treaty| Geographical Scope             | Primary Regulatory Mandate           |
+--------------------+--------------------------------+--------------------------------------+
| Basel Convention   | Global (UNEP framework,        | Requires Prior Informed Consent (PIC)|
| (1989)             | 189+ ratifying nations)        | for transboundary hazardous waste;   |
|                    |                                | Basel Ban Amendment halts exports.   |
+--------------------+--------------------------------+--------------------------------------+
| Bamako Convention  | African Continent Specific     | Total, unconditional ban on all      |
| (1991)             | (AU Member States)             | hazardous waste imports into Africa; |
|                    |                                | treats dumping as a criminal act.    |
+--------------------+--------------------------------+--------------------------------------+
| Rotterdam          | Global Multilateral Agreement  | Prior Informed Consent procedure for |
| Convention (1998)  |                                | trade in dangerous industrial        |
|                    |                                | chemicals and toxic pesticides.      |
+--------------------+--------------------------------+--------------------------------------+"""
                    },
                    {
                        "heading": "The Basel Ban Amendment",
                        "text": "Adopted in 1995 and entered into international legal force in 2019, the <b>Basel Ban Amendment</b> prohibits all exports of hazardous wastes (for both disposal and recovery operations) from Annex VII countries (OECD, EU, Liechtenstein) to non-Annex VII developing countries, closing loopholes previously used to export under the guise of recycling."
                    },
                    {
                        "heading": "Enforcement Challenges",
                        "text": "Key enforcement hurdles include: (1) Fragmented customs enforcement, (2) Differing legal definitions of 'waste' versus 'second-hand reusable equipment', and (3) Non-ratification by major economies like the United States, which facilitates alternate export channels."
                    }
                ]
            }
        ]
    }
]

pdf_path = os.path.join("generated_pdfs", "JNTUGV_EWM_R23_Complete_Exam_Guide.pdf")
build_subject_pdf(pdf_path, "E-Waste Management", "R2341043", ewm_data)
