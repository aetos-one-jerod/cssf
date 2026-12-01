---
title: "CSSF to NIST CSF 2.0 crosswalk"
slug: cssf-to-nist-csf-2-0
category: crosswalks
tags:
  - cssf
  - nist-csf
last_reviewed: 2026-12-01
---


# CSSF to NIST CSF 2.0

NIST Cybersecurity Framework 2.0 organizes outcomes into six functions: Govern, Identify, Protect, Detect, Respond, and Recover. The tables map each CSSF control to subcategories, then list each subcategory with the CSSF controls touching the subcategory.

## CSSF controls to subcategories

### Govern Your Risk

| CSSF | Subcategory | Type |
| --- | --- | --- |
| GV1 | GV.RR-01 Organizational leadership is responsible and accountable for cybersecurity risk and fosters a culture which is risk-aware, ethical, and continually improving | Primary |
|  | GV.RR-02 Roles, responsibilities, and authorities related to cybersecurity risk management are established, communicated, understood, and enforced | Primary |
|  | GV.OC-02 Internal and external stakeholders are understood, and their needs and expectations regarding cybersecurity risk management are understood and considered | Primary |
| GV2 | GV.RM-01 Risk management objectives are established and agreed to by organizational stakeholders | Primary |
|  | GV.RM-04 Strategic direction describing appropriate risk response options is established and communicated | Primary |
|  | ID.AM-05 Assets are prioritized based on classification, criticality, resources, and impact on the mission | Primary |
| GV3 | ID.AM-01 Inventories of hardware managed by the organization are maintained | Primary |
|  | ID.AM-02 Inventories of software, services, and systems managed by the organization are maintained | Primary |
|  | ID.AM-03 Representations of the organization's authorized network communication and internal and external network data flows are maintained | Primary |
|  | ID.AM-04 Inventories of services provided by suppliers are maintained | Primary |
| GV4 | GV.RM-06 A standardized method for calculating, documenting, categorizing, and prioritizing cybersecurity risks is established and communicated | Primary |
|  | GV.SC-01 A cybersecurity supply chain risk management program, strategy, objectives, policies, and processes are established and agreed to by organizational stakeholders | Workbook only |

### Protect Your Identities

| CSSF | Subcategory | Type |
| --- | --- | --- |
| ID1 | PR.AA-01 Identities and credentials for authorized users, services, and hardware are managed by the organization | Primary |
|  | PR.AA-02 Identities are proofed and bound to credentials based on the context of interactions | Primary |
|  | PR.AA-03 Users, services, and hardware are authenticated | Primary |
| ID2 | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Primary |
|  | PR.AA-01 Identities and credentials for authorized users, services, and hardware are managed by the organization | Primary |
| ID3 | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Primary |
|  | ID.AM-05 Assets are prioritized based on classification, criticality, resources, and impact on the mission | Workbook only |
| ID4 | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Supporting |
|  | DE.CM-03 Personnel activity and technology usage are monitored to find potentially adverse events | Primary |
|  | PR.PS-04 Log records are generated and made available for continuous monitoring | Primary |
| ID5 | GV.SC-04 Suppliers are known and prioritized by criticality | Workbook only |
|  | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Primary |
|  | ID.AM-02 Inventories of software, services, and systems managed by the organization are maintained | Supporting |

### Protect Your Devices

| CSSF | Subcategory | Type |
| --- | --- | --- |
| DV1 | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Primary |
|  | PR.PS-05 Installation and execution of unauthorized software are prevented | Supporting |
|  | DE.AE-02 Potentially adverse events are analyzed to better understand associated activities | Primary |
| DV2 | ID.RA-01 Vulnerabilities in assets are identified, validated, and recorded | Primary |
|  | ID.RA-06 Risk responses are chosen, prioritized, planned, tracked, and communicated | Workbook only |
|  | PR.PS-02 Software is maintained, replaced, and removed commensurate with risk | Primary |
| DV3 | PR.PS-01 Configuration management practices are established and applied | Primary |
|  | PR.IR-01 Networks and environments are protected from unauthorized logical access and usage | Workbook only |
| DV4 | ID.AM-08 Systems, hardware, software, services, and data are managed throughout their life cycles | Supporting |
|  | PR.PS-02 Software is maintained, replaced, and removed commensurate with risk | Primary |
| DV5 | PR.PS-01 Configuration management practices are established and applied | Primary |
|  | ID.RA-07 Changes and exceptions are managed, assessed for risk impact, recorded, and tracked | Primary |
|  | GV.SC-07 The risks posed by a supplier, their products and services, and other third parties are understood, recorded, prioritized, assessed, responded to, and monitored over the course of the relationship | Supporting |

### Protect Your Networks

| CSSF | Subcategory | Type |
| --- | --- | --- |
| NW1 | ID.AM-01 Inventories of hardware managed by the organization are maintained | Supporting |
|  | PR.IR-01 Networks and environments are protected from unauthorized logical access and usage | Supporting |
|  | DE.CM-02 The physical environment is monitored to find potentially adverse events | Workbook only |
| NW2 | PR.DS-02 The confidentiality, integrity, and availability of data-in-transit are protected | Supporting |
|  | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Primary |
|  | PR.AT-01 Personnel are provided with awareness and training so they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind | Supporting |
| NW3 | PR.IR-01 Networks and environments are protected from unauthorized logical access and usage | Primary |
|  | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Workbook only |
| NW4 | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Supporting |
|  | DE.AE-03 Information is correlated from multiple sources | Primary |
|  | PR.PS-04 Log records are generated and made available for continuous monitoring | Primary |
| NW5 | ID.RA-01 Vulnerabilities in assets are identified, validated, and recorded | Primary |
|  | PR.PS-06 Secure software development practices are integrated, and their performance is monitored throughout the software development life cycle | Primary |
|  | DE.CM-09 Computing hardware and software, runtime environments, and their data are monitored to find potentially adverse events | Supporting |

### Protect Your Data

| CSSF | Subcategory | Type |
| --- | --- | --- |
| DA1 | PR.DS-11 Backups of data are created, protected, maintained, and tested | Primary |
|  | RC.RP-01 The recovery portion of the incident response plan is executed once initiated from the incident response process | Supporting |
|  | RC.RP-04 Critical mission functions and cybersecurity risk management are considered to establish post-incident operational norms | Workbook only |
| DA2 | PR.DS-01 The confidentiality, integrity, and availability of data-at-rest are protected | Primary |
|  | PR.DS-02 The confidentiality, integrity, and availability of data-in-transit are protected | Primary |
| DA3 | ID.AM-07 Inventories of data and corresponding metadata for designated data types are maintained | Primary |
|  | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Supporting |
|  | PR.DS-01 The confidentiality, integrity, and availability of data-at-rest are protected | Primary |
| DA4 | PR.AT-01 Personnel are provided with awareness and training so they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind | Primary |
|  | GV.PO-01 Policy for managing cybersecurity risks is established based on organizational context, cybersecurity strategy, and priorities and is communicated and enforced | Workbook only |
|  | DE.CM-09 Computing hardware and software, runtime environments, and their data are monitored to find potentially adverse events | Workbook only |
| DA5 | GV.OC-03 Legal, regulatory, and contractual requirements regarding cybersecurity, including privacy and civil liberties obligations, are understood and managed | Supporting |
|  | ID.IM-04 Incident response plans and other cybersecurity plans affecting operations are established, communicated, maintained, and improved | Primary |
|  | RS.CO-02 Internal and external stakeholders are notified of incidents | Primary |

### Protect Your People

| CSSF | Subcategory | Type |
| --- | --- | --- |
| PE1 | PR.AT-01 Personnel are provided with awareness and training so they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind | Primary |
|  | PR.AT-02 Individuals in specialized roles are provided with awareness and training so they possess the knowledge and skills to perform relevant tasks with cybersecurity risks in mind | Primary |
|  | PR.AA-03 Users, services, and hardware are authenticated | Workbook only |
| PE2 | RS.MA-01 The incident response plan is executed in coordination with relevant third parties once an incident is declared | Primary |
|  | ID.IM-02 Improvements are identified from security tests and exercises, including those done in coordination with suppliers and relevant third parties | Primary |
|  | RC.RP-01 The recovery portion of the incident response plan is executed once initiated from the incident response process | Primary |
| PE3 | PR.AA-01 Identities and credentials for authorized users, services, and hardware are managed by the organization | Supporting |
|  | GV.RR-04 Cybersecurity is included in human resources practices | Primary |
|  | ID.AM-05 Assets are prioritized based on classification, criticality, resources, and impact on the mission | Workbook only |
| PE4 | PR.PS-01 Configuration management practices are established and applied | Primary |
|  | PR.DS-01 The confidentiality, integrity, and availability of data-at-rest are protected | Supporting |
|  | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Supporting |

### Protect Your Partnerships

| CSSF | Subcategory | Type |
| --- | --- | --- |
| PA1 | GV.SC-01 A cybersecurity supply chain risk management program, strategy, objectives, policies, and processes are established and agreed to by organizational stakeholders | Primary |
|  | GV.SC-04 Suppliers are known and prioritized by criticality | Primary |
|  | GV.SC-07 The risks posed by a supplier, their products and services, and other third parties are understood, recorded, prioritized, assessed, responded to, and monitored over the course of the relationship | Primary |
| PA2 | GV.SC-04 Suppliers are known and prioritized by criticality | Supporting |
|  | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | Primary |
|  | PR.AA-01 Identities and credentials for authorized users, services, and hardware are managed by the organization | Primary |
| PA3 | PR.AA-06 Physical access to assets is managed, monitored, and enforced commensurate with risk | Primary |
|  | ID.AM-01 Inventories of hardware managed by the organization are maintained | Supporting |
| PA4 | GV.SC-02 Cybersecurity roles and responsibilities for suppliers, customers, and partners are established, communicated, and coordinated internally and externally | Primary |
|  | GV.SC-08 Relevant suppliers and other third parties are included in incident planning, response, and recovery activities | Primary |
|  | ID.AM-04 Inventories of services provided by suppliers are maintained | Supporting |
| PA5 | GV.SC-05 Requirements to address cybersecurity risks in supply chains are established, prioritized, and integrated into contracts and other types of agreements with suppliers and other relevant third parties | Primary |
|  | GV.SC-06 Planning and due diligence are performed to reduce risks before entering into formal supplier or other third-party relationships | Primary |
|  | GV.SC-08 Relevant suppliers and other third parties are included in incident planning, response, and recovery activities | Primary |

### Protect Your Uptime

| CSSF | Subcategory | Type |
| --- | --- | --- |
| UP1 | DE.CM-01 Networks and network services are monitored to find potentially adverse events | Primary |
|  | DE.AE-06 Information on adverse events is provided to authorized staff and tools | Primary |
|  | RS.MA-02 Incident reports are triaged and validated | Primary |
|  | RS.MI-01 Incidents are contained | Primary |
| UP2 | RC.RP-01 The recovery portion of the incident response plan is executed once initiated from the incident response process | Supporting |
|  | RC.RP-02 Recovery actions are selected, scoped, prioritized, and performed | Primary |
|  | RC.RP-04 Critical mission functions and cybersecurity risk management are considered to establish post-incident operational norms | Workbook only |
|  | RC.RP-05 The integrity of restored assets is verified, systems and services are restored, and normal operating status is confirmed | Primary |
| UP3 | RC.RP-03 The integrity of backups and other restoration assets is verified before using them for restoration | Workbook only |
|  | ID.IM-01 Improvements are identified from evaluations | Workbook only |
| UP4 | ID.AM-04 Inventories of services provided by suppliers are maintained | Supporting |
|  | ID.AM-05 Assets are prioritized based on classification, criticality, resources, and impact on the mission | Primary |
|  | RC.RP-03 The integrity of backups and other restoration assets is verified before using them for restoration | Workbook only |
| UP5 | RS.MA-01 The incident response plan is executed in coordination with relevant third parties once an incident is declared | Primary |
|  | RS.CO-02 Internal and external stakeholders are notified of incidents | Primary |
|  | RS.CO-03 Information is shared with designated internal and external stakeholders | Primary |
|  | RC.CO-03 Recovery activities and progress in restoring operational capabilities are communicated to designated internal and external stakeholders | Primary |

## Reverse index by function and category

Rows come from the workbook crosswalk and the NIST CSF 2.0 CSSF roadmap. A blank CSSF column means the roadmap uses the subcategory and the workbook crosswalk does not.

### Govern

| Category | Subcategory | CSSF controls | Roadmap projects |
| --- | --- | --- | --- |
| GV.OC | GV.OC-01 The organizational mission is understood and informs cybersecurity risk management |  | PRJ-11 (primary) |
| GV.OC | GV.OC-02 Internal and external stakeholders are understood, and their needs and expectations regarding cybersecurity risk management are understood and considered | GV1 | PRJ-11 (primary) |
| GV.OC | GV.OC-03 Legal, regulatory, and contractual requirements regarding cybersecurity, including privacy and civil liberties obligations, are understood and managed | DA5 | PRJ-11 (primary), PRJ-13 (supporting) |
| GV.OC | GV.OC-04 Critical objectives, capabilities, and services on which external stakeholders depend, or which stakeholders expect from the organization, are understood and communicated |  | PRJ-07 (primary), PRJ-12 (supporting) |
| GV.OC | GV.OC-05 Outcomes, capabilities, and services on which the organization depends are understood and communicated |  | PRJ-07 (primary) |
| GV.OV | GV.OV-01 Cybersecurity risk management strategy outcomes are reviewed to inform and adjust strategy and direction |  | PRJ-11 (primary) |
| GV.OV | GV.OV-02 The cybersecurity risk management strategy is reviewed and adjusted to ensure coverage of organizational requirements and risks |  | PRJ-11 (primary) |
| GV.OV | GV.OV-03 Organizational cybersecurity risk management performance is evaluated and reviewed for adjustments needed |  | PRJ-11 (primary) |
| GV.PO | GV.PO-01 Policy for managing cybersecurity risks is established based on organizational context, cybersecurity strategy, and priorities and is communicated and enforced | DA4 | PRJ-11 (primary) |
| GV.PO | GV.PO-02 Policy for managing cybersecurity risks is reviewed, updated, communicated, and enforced to reflect changes in requirements, threats, technology, and organizational mission |  | PRJ-11 (primary) |
| GV.RM | GV.RM-01 Risk management objectives are established and agreed to by organizational stakeholders | GV2 | PRJ-07 (primary) |
| GV.RM | GV.RM-02 Risk appetite and risk tolerance statements are established, communicated, and maintained |  | PRJ-07 (primary) |
| GV.RM | GV.RM-03 Cybersecurity risk management activities and outcomes are included in enterprise risk management processes |  | PRJ-07 (primary) |
| GV.RM | GV.RM-04 Strategic direction describing appropriate risk response options is established and communicated | GV2 | PRJ-07 (primary) |
| GV.RM | GV.RM-05 Lines of communication across the organization are established for cybersecurity risks, including risks from suppliers and other third parties |  | PRJ-11 (primary) |
| GV.RM | GV.RM-06 A standardized method for calculating, documenting, categorizing, and prioritizing cybersecurity risks is established and communicated | GV4 | PRJ-07 (primary) |
| GV.RM | GV.RM-07 Strategic opportunities (i.e., positive risks) are characterized and are included in organizational cybersecurity risk discussions |  | PRJ-07 (primary) |
| GV.RR | GV.RR-01 Organizational leadership is responsible and accountable for cybersecurity risk and fosters a culture which is risk-aware, ethical, and continually improving | GV1 | PRJ-11 (primary) |
| GV.RR | GV.RR-02 Roles, responsibilities, and authorities related to cybersecurity risk management are established, communicated, understood, and enforced | GV1 | PRJ-11 (primary) |
| GV.RR | GV.RR-03 Adequate resources are allocated commensurate with the cybersecurity risk strategy, roles, responsibilities, and policies |  | PRJ-11 (primary) |
| GV.RR | GV.RR-04 Cybersecurity is included in human resources practices | PE3 | PRJ-08 (primary) |
| GV.SC | GV.SC-01 A cybersecurity supply chain risk management program, strategy, objectives, policies, and processes are established and agreed to by organizational stakeholders | GV4, PA1 | PRJ-02 (primary) |
| GV.SC | GV.SC-02 Cybersecurity roles and responsibilities for suppliers, customers, and partners are established, communicated, and coordinated internally and externally | PA4 | PRJ-02 (primary) |
| GV.SC | GV.SC-03 Cybersecurity supply chain risk management is integrated into cybersecurity and enterprise risk management, risk assessment, and improvement processes |  | PRJ-02 (primary), PRJ-07 (supporting) |
| GV.SC | GV.SC-04 Suppliers are known and prioritized by criticality | ID5, PA1, PA2 | PRJ-02 (primary) |
| GV.SC | GV.SC-05 Requirements to address cybersecurity risks in supply chains are established, prioritized, and integrated into contracts and other types of agreements with suppliers and other relevant third parties | PA5 | PRJ-02 (primary) |
| GV.SC | GV.SC-06 Planning and due diligence are performed to reduce risks before entering into formal supplier or other third-party relationships | PA5 | PRJ-02 (primary) |
| GV.SC | GV.SC-07 The risks posed by a supplier, their products and services, and other third parties are understood, recorded, prioritized, assessed, responded to, and monitored over the course of the relationship | DV5, PA1 | PRJ-02 (primary) |
| GV.SC | GV.SC-08 Relevant suppliers and other third parties are included in incident planning, response, and recovery activities | PA4, PA5 | PRJ-02 (primary), PRJ-13 (supporting) |
| GV.SC | GV.SC-09 Supply chain security practices are integrated into cybersecurity and enterprise risk management programs, and their performance is monitored throughout the technology product and service life cycle |  | PRJ-02 (primary) |
| GV.SC | GV.SC-10 Cybersecurity supply chain risk management plans include provisions for activities occurring after the conclusion of a partnership or service agreement |  | PRJ-02 (primary) |

### Identify

| Category | Subcategory | CSSF controls | Roadmap projects |
| --- | --- | --- | --- |
| ID.AM | ID.AM-01 Inventories of hardware managed by the organization are maintained | GV3, NW1, PA3 | PRJ-06 (primary), PRJ-03 (supporting) |
| ID.AM | ID.AM-02 Inventories of software, services, and systems managed by the organization are maintained | GV3, ID5 | PRJ-06 (primary) |
| ID.AM | ID.AM-03 Representations of the organization's authorized network communication and internal and external network data flows are maintained | GV3 | PRJ-06 (primary), PRJ-16 (supporting) |
| ID.AM | ID.AM-04 Inventories of services provided by suppliers are maintained | GV3, PA4, UP4 | PRJ-06 (primary), PRJ-02, PRJ-07 (supporting) |
| ID.AM | ID.AM-05 Assets are prioritized based on classification, criticality, resources, and impact on the mission | GV2, ID3, PE3, UP4 | PRJ-07 (primary) |
| ID.AM | ID.AM-07 Inventories of data and corresponding metadata for designated data types are maintained | DA3 | PRJ-15 (primary) |
| ID.AM | ID.AM-08 Systems, hardware, software, services, and data are managed throughout their life cycles | DV4 | PRJ-06 (primary) |
| ID.IM | ID.IM-01 Improvements are identified from evaluations | UP3 | PRJ-11 (primary) |
| ID.IM | ID.IM-02 Improvements are identified from security tests and exercises, including those done in coordination with suppliers and relevant third parties | PE2 | PRJ-13 (primary) |
| ID.IM | ID.IM-03 Improvements are identified from execution of operational processes, procedures, and activities |  | PRJ-11 (primary) |
| ID.IM | ID.IM-04 Incident response plans and other cybersecurity plans affecting operations are established, communicated, maintained, and improved | DA5 | PRJ-13 (primary), PRJ-12 (supporting) |
| ID.RA | ID.RA-01 Vulnerabilities in assets are identified, validated, and recorded | DV2, NW5 | PRJ-03 (primary) |
| ID.RA | ID.RA-02 Cyber threat intelligence is received from information sharing forums and sources |  | PRJ-05 (primary) |
| ID.RA | ID.RA-03 Internal and external threats to the organization are identified and recorded |  | PRJ-07 (primary) |
| ID.RA | ID.RA-04 Potential impacts and likelihoods of threats exploiting vulnerabilities are identified and recorded |  | PRJ-07 (primary) |
| ID.RA | ID.RA-05 Threats, vulnerabilities, likelihoods, and impacts are used to understand inherent risk and inform risk response prioritization |  | PRJ-07 (primary) |
| ID.RA | ID.RA-06 Risk responses are chosen, prioritized, planned, tracked, and communicated | DV2 | PRJ-07 (primary) |
| ID.RA | ID.RA-07 Changes and exceptions are managed, assessed for risk impact, recorded, and tracked | DV5 | PRJ-09 (primary) |
| ID.RA | ID.RA-08 Processes for receiving, analyzing, and responding to vulnerability disclosures are established |  | PRJ-03 (primary) |
| ID.RA | ID.RA-09 The authenticity and integrity of hardware and software are assessed prior to acquisition and use |  | PRJ-02 (primary) |
| ID.RA | ID.RA-10 Critical suppliers are assessed prior to acquisition |  | PRJ-02 (primary) |

### Protect

| Category | Subcategory | CSSF controls | Roadmap projects |
| --- | --- | --- | --- |
| PR.AA | PR.AA-01 Identities and credentials for authorized users, services, and hardware are managed by the organization | ID1, ID2, PA2, PE3 | PRJ-01 (primary) |
| PR.AA | PR.AA-02 Identities are proofed and bound to credentials based on the context of interactions | ID1 | PRJ-01 (primary), PRJ-08 (supporting) |
| PR.AA | PR.AA-03 Users, services, and hardware are authenticated | ID1, PE1 | PRJ-01 (primary) |
| PR.AA | PR.AA-04 Identity assertions are protected, conveyed, and verified |  | PRJ-01 (primary) |
| PR.AA | PR.AA-05 Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties | DA3, ID2, ID3, ID5, NW3, PA2, PE4 | PRJ-01 (primary), PRJ-15 (supporting) |
| PR.AA | PR.AA-06 Physical access to assets is managed, monitored, and enforced commensurate with risk | PA3 | PRJ-10 (primary) |
| PR.AT | PR.AT-01 Personnel are provided with awareness and training so they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind | DA4, NW2, PE1 | PRJ-08 (primary) |
| PR.AT | PR.AT-02 Individuals in specialized roles are provided with awareness and training so they possess the knowledge and skills to perform relevant tasks with cybersecurity risks in mind | PE1 | PRJ-08 (primary) |
| PR.DS | PR.DS-01 The confidentiality, integrity, and availability of data-at-rest are protected | DA2, DA3, PE4 | PRJ-15 (primary), PRJ-09 (supporting) |
| PR.DS | PR.DS-02 The confidentiality, integrity, and availability of data-in-transit are protected | DA2, NW2 | PRJ-15 (primary), PRJ-05, PRJ-16 (supporting) |
| PR.DS | PR.DS-10 The confidentiality, integrity, and availability of data-in-use are protected |  | PRJ-15 (primary) |
| PR.DS | PR.DS-11 Backups of data are created, protected, maintained, and tested | DA1 | PRJ-04 (primary) |
| PR.IR | PR.IR-01 Networks and environments are protected from unauthorized logical access and usage | DV3, NW1, NW3 | PRJ-16 (primary) |
| PR.IR | PR.IR-02 The organization's technology assets are protected from environmental threats |  | PRJ-12 (primary), PRJ-10 (supporting) |
| PR.IR | PR.IR-03 Mechanisms are implemented to achieve resilience requirements in normal and adverse situations |  | PRJ-12 (primary) |
| PR.IR | PR.IR-04 Adequate resource capacity to ensure availability is maintained |  | PRJ-12 (primary) |
| PR.PS | PR.PS-01 Configuration management practices are established and applied | DV3, DV5, PE4 | PRJ-09 (primary) |
| PR.PS | PR.PS-02 Software is maintained, replaced, and removed commensurate with risk | DV2, DV4 | PRJ-03 (primary) |
| PR.PS | PR.PS-03 Hardware is maintained, replaced, and removed commensurate with risk |  | PRJ-06 (primary) |
| PR.PS | PR.PS-04 Log records are generated and made available for continuous monitoring | ID4, NW4 | PRJ-14 (primary) |
| PR.PS | PR.PS-05 Installation and execution of unauthorized software are prevented | DV1 | PRJ-09 (primary), PRJ-05 (supporting) |
| PR.PS | PR.PS-06 Secure software development practices are integrated, and their performance is monitored throughout the software development life cycle | NW5 | PRJ-03 (primary) |

### Detect

| Category | Subcategory | CSSF controls | Roadmap projects |
| --- | --- | --- | --- |
| DE.AE | DE.AE-02 Potentially adverse events are analyzed to better understand associated activities | DV1 | PRJ-05 (primary) |
| DE.AE | DE.AE-03 Information is correlated from multiple sources | NW4 | PRJ-14 (primary) |
| DE.AE | DE.AE-04 The estimated impact and scope of adverse events are understood |  | PRJ-05 (primary) |
| DE.AE | DE.AE-06 Information on adverse events is provided to authorized staff and tools | UP1 | PRJ-05 (primary) |
| DE.AE | DE.AE-07 Cyber threat intelligence and other contextual information are integrated into the analysis |  | PRJ-05 (primary) |
| DE.AE | DE.AE-08 Incidents are declared when adverse events meet the defined incident criteria |  | PRJ-05 (primary), PRJ-13 (supporting) |
| DE.CM | DE.CM-01 Networks and network services are monitored to find potentially adverse events | DV1, ID4, NW2, NW4, UP1 | PRJ-05 (primary), PRJ-14 (supporting) |
| DE.CM | DE.CM-02 The physical environment is monitored to find potentially adverse events | NW1 | PRJ-10 (primary) |
| DE.CM | DE.CM-03 Personnel activity and technology usage are monitored to find potentially adverse events | ID4 | PRJ-14 (primary), PRJ-01 (supporting) |
| DE.CM | DE.CM-06 External service provider activities and services are monitored to find potentially adverse events |  | PRJ-02 (primary), PRJ-14 (supporting) |
| DE.CM | DE.CM-09 Computing hardware and software, runtime environments, and their data are monitored to find potentially adverse events | DA4, NW5 | PRJ-05 (primary), PRJ-03 (supporting) |

### Respond

| Category | Subcategory | CSSF controls | Roadmap projects |
| --- | --- | --- | --- |
| RS.AN | RS.AN-03 Analysis is performed to establish what has taken place during an incident and the root cause of the incident |  | PRJ-13 (primary) |
| RS.AN | RS.AN-06 Actions performed during an investigation are recorded, and the records' integrity and provenance are preserved |  | PRJ-13 (primary) |
| RS.AN | RS.AN-07 Incident data and metadata are collected, and their integrity and provenance are preserved |  | PRJ-14 (primary) |
| RS.AN | RS.AN-08 An incident's magnitude is estimated and validated |  | PRJ-13 (primary) |
| RS.CO | RS.CO-02 Internal and external stakeholders are notified of incidents | DA5, UP5 | PRJ-13 (primary) |
| RS.CO | RS.CO-03 Information is shared with designated internal and external stakeholders | UP5 | PRJ-13 (primary) |
| RS.MA | RS.MA-01 The incident response plan is executed in coordination with relevant third parties once an incident is declared | PE2, UP5 | PRJ-13 (primary) |
| RS.MA | RS.MA-02 Incident reports are triaged and validated | UP1 | PRJ-05 (primary) |
| RS.MA | RS.MA-03 Incidents are categorized and prioritized |  | PRJ-05 (primary) |
| RS.MA | RS.MA-04 Incidents are escalated or elevated as needed |  | PRJ-13 (primary) |
| RS.MA | RS.MA-05 The criteria for initiating incident recovery are applied |  | PRJ-13 (primary) |
| RS.MI | RS.MI-01 Incidents are contained | UP1 | PRJ-05 (primary) |
| RS.MI | RS.MI-02 Incidents are eradicated |  | PRJ-05 (primary) |

### Recover

| Category | Subcategory | CSSF controls | Roadmap projects |
| --- | --- | --- | --- |
| RC.CO | RC.CO-03 Recovery activities and progress in restoring operational capabilities are communicated to designated internal and external stakeholders | UP5 | PRJ-13 (primary) |
| RC.CO | RC.CO-04 Public updates on incident recovery are shared using approved methods and messaging |  | PRJ-13 (primary) |
| RC.RP | RC.RP-01 The recovery portion of the incident response plan is executed once initiated from the incident response process | DA1, PE2, UP2 | PRJ-13 (primary), PRJ-04 (supporting) |
| RC.RP | RC.RP-02 Recovery actions are selected, scoped, prioritized, and performed | UP2 | PRJ-04 (primary) |
| RC.RP | RC.RP-03 The integrity of backups and other restoration assets is verified before using them for restoration | UP3, UP4 | PRJ-04 (primary) |
| RC.RP | RC.RP-04 Critical mission functions and cybersecurity risk management are considered to establish post-incident operational norms | DA1, UP2 | PRJ-12 (primary) |
| RC.RP | RC.RP-05 The integrity of restored assets is verified, systems and services are restored, and normal operating status is confirmed | UP2 | PRJ-04 (primary) |
| RC.RP | RC.RP-06 The end of incident recovery is declared based on criteria, and incident-related documentation is completed |  | PRJ-13 (primary) |

[Back to crosswalks](README.md)
