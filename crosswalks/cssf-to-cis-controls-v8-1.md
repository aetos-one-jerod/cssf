---
title: "CSSF to CIS Controls v8.1 crosswalk"
slug: cssf-to-cis-controls-v8-1
category: crosswalks
tags:
  - cssf
  - cis-controls
last_reviewed: 2026-12-01
---


# CSSF to CIS Controls v8.1

CIS Critical Security Controls v8.1 hold 18 Controls and 153 Safeguards. The tables map each CSSF control to Safeguards, then list all 153 Safeguards with the CSSF controls touching each one. Read the CIS document for Safeguard text and Implementation Group assignments.

## CSSF controls to Safeguards

### Govern Your Risk

| CSSF | Primary | Supporting |
| --- | --- | --- |
| GV1 | None | 17.1 Designate Personnel to Manage Incident Handling<br>17.5 Assign Key Roles and Responsibilities |
| GV2 | None | 3.7 Establish and Maintain a Data Classification Scheme<br>11.1 Establish and Maintain a Data Recovery Process |
| GV3 | 1.1 Establish and Maintain Detailed Enterprise Asset Inventory<br>2.1 Establish and Maintain a Software Inventory<br>3.2 Establish and Maintain a Data Inventory<br>5.1 Establish and Maintain an Inventory of Accounts | 1.2 Address Unauthorized Assets<br>1.3 Use an Active Discovery Tool<br>2.4 Use Automated Software Inventory Tools<br>5.5 Establish and Maintain an Inventory of Service Accounts<br>6.6 Establish and Maintain an Inventory of Authentication and Authorization Systems<br>15.1 Establish and Maintain an Inventory of Service Providers |
| GV4 | None | 17.4 Establish and Maintain an Incident Response Process |

- GV1: CIS Controls v8.1 has no safeguard for executive accountability or board reporting. Mapping is supporting only.
- GV2: CIS Controls v8.1 has no business impact analysis safeguard. Mapping is supporting only.
- GV4: CIS Controls v8.1 has no cyber insurance safeguard. Mapping is supporting only.

### Protect Your Identities

| CSSF | Primary | Supporting |
| --- | --- | --- |
| ID1 | 6.3 Require MFA for Externally-Exposed Applications<br>6.4 Require MFA for Remote Network Access<br>6.5 Require MFA for Administrative Access | 5.2 Use Unique Passwords |
| ID2 | 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts | 6.5 Require MFA for Administrative Access<br>6.8 Define and Maintain Role-Based Access Control<br>12.8 Establish and Maintain Dedicated Computing Resources for All Administrative Work |
| ID3 | 5.1 Establish and Maintain an Inventory of Accounts<br>5.3 Disable Dormant Accounts<br>5.5 Establish and Maintain an Inventory of Service Accounts | 5.6 Centralize Account Management<br>6.1 Establish an Access Granting Process<br>6.2 Establish an Access Revoking Process<br>6.8 Define and Maintain Role-Based Access Control |
| ID4 | 8.2 Collect Audit Logs<br>8.9 Centralize Audit Logs<br>8.10 Retain Audit Logs | 8.4 Standardize Time Synchronization<br>8.5 Collect Detailed Audit Logs<br>8.11 Conduct Audit Log Reviews<br>13.1 Centralize Security Event Alerting |
| ID5 | None | 2.1 Establish and Maintain a Software Inventory<br>2.3 Address Unauthorized Software<br>3.3 Configure Data Access Control Lists<br>6.8 Define and Maintain Role-Based Access Control |

- ID5: CIS Controls v8.1 has no AI-specific safeguard. Mapping is supporting only.

### Protect Your Devices

| CSSF | Primary | Supporting |
| --- | --- | --- |
| DV1 | 10.1 Deploy and Maintain Anti-Malware Software<br>10.6 Centrally Manage Anti-Malware Software<br>10.7 Use Behavior-Based Anti-Malware Software | 10.2 Configure Automatic Anti-Malware Signature Updates<br>10.5 Enable Anti-Exploitation Features<br>13.2 Deploy a Host-Based Intrusion Detection Solution<br>13.7 Deploy a Host-Based Intrusion Prevention Solution |
| DV2 | 7.1 Establish and Maintain a Vulnerability Management Process<br>7.2 Establish and Maintain a Remediation Process<br>7.3 Perform Automated Operating System Patch Management<br>7.4 Perform Automated Application Patch Management<br>7.7 Remediate Detected Vulnerabilities | 2.2 Ensure Authorized Software is Currently Supported<br>7.5 Perform Automated Vulnerability Scans of Internal Enterprise Assets<br>7.6 Perform Automated Vulnerability Scans of Externally-Exposed Enterprise Assets |
| DV3 | 4.1 Establish and Maintain a Secure Configuration Process<br>4.2 Establish and Maintain a Secure Configuration Process for Network Infrastructure | 4.6 Securely Manage Enterprise Assets and Software<br>4.7 Manage Default Accounts on Enterprise Assets and Software<br>4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software |
| DV4 | 2.2 Ensure Authorized Software is Currently Supported<br>12.1 Ensure Network Infrastructure is Up-to-Date | 1.1 Establish and Maintain Detailed Enterprise Asset Inventory<br>2.1 Establish and Maintain a Software Inventory<br>9.1 Ensure Use of Only Fully Supported Browsers and Email Clients |
| DV5 | None | 7.4 Perform Automated Application Patch Management<br>15.6 Monitor Service Providers<br>16.8 Separate Production and Non-Production Systems |

- DV5: CIS Controls v8.1 has no change management safeguard. Mapping is supporting only.

### Protect Your Networks

| CSSF | Primary | Supporting |
| --- | --- | --- |
| NW1 | 7.6 Perform Automated Vulnerability Scans of Externally-Exposed Enterprise Assets | 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software<br>12.3 Securely Manage Network Infrastructure<br>13.5 Manage Access Control for Remote Assets |
| NW2 | 9.5 Implement DMARC<br>9.6 Block Unnecessary File Types<br>9.7 Deploy and Maintain Email Server Anti-Malware Protections | 9.2 Use DNS Filtering Services<br>9.3 Maintain and Enforce Network-Based URL Filters<br>14.2 Train Workforce Members to Recognize Social Engineering Attacks |
| NW3 | 12.2 Establish and Maintain a Secure Network Architecture<br>13.4 Perform Traffic Filtering Between Network Segments | 3.12 Segment Data Processing and Storage Based on Sensitivity<br>12.4 Establish and Maintain Architecture Diagram(s)<br>13.9 Deploy Port-Level Access Control |
| NW4 | 8.1 Establish and Maintain an Audit Log Management Process<br>8.2 Collect Audit Logs<br>8.3 Ensure Adequate Audit Log Storage<br>8.9 Centralize Audit Logs<br>8.10 Retain Audit Logs | 8.4 Standardize Time Synchronization<br>8.6 Collect DNS Query Audit Logs<br>8.11 Conduct Audit Log Reviews<br>8.12 Collect Service Provider Logs<br>13.6 Collect Network Traffic Flow Logs |
| NW5 | 16.2 Establish and Maintain a Process to Accept and Address Software Vulnerabilities<br>16.6 Establish and Maintain a Severity Rating System and Process for Application Vulnerabilities | 13.10 Perform Application Layer Filtering<br>16.1 Establish and Maintain a Secure Application Development Process<br>16.4 Establish and Manage an Inventory of Third-Party Software Components<br>16.5 Use Up-to-Date and Trusted Third-Party Software Components<br>16.12 Implement Code-Level Security Checks<br>16.13 Conduct Application Penetration Testing<br>18.2 Perform Periodic External Penetration Tests |

### Protect Your Data

| CSSF | Primary | Supporting |
| --- | --- | --- |
| DA1 | 11.1 Establish and Maintain a Data Recovery Process<br>11.2 Perform Automated Backups<br>11.3 Protect Recovery Data<br>11.4 Establish and Maintain an Isolated Instance of Recovery Data<br>11.5 Test Data Recovery | None |
| DA2 | 3.6 Encrypt Data on End-User Devices<br>3.10 Encrypt Sensitive Data in Transit<br>3.11 Encrypt Sensitive Data at Rest | 3.9 Encrypt Data on Removable Media |
| DA3 | 3.2 Establish and Maintain a Data Inventory<br>3.3 Configure Data Access Control Lists<br>3.7 Establish and Maintain a Data Classification Scheme | 3.1 Establish and Maintain a Data Management Process<br>3.8 Document Data Flows<br>3.12 Segment Data Processing and Storage Based on Sensitivity<br>3.13 Deploy a Data Loss Prevention Solution<br>3.14 Log Sensitive Data Access<br>6.8 Define and Maintain Role-Based Access Control |
| DA4 | None | 9.5 Implement DMARC<br>14.2 Train Workforce Members to Recognize Social Engineering Attacks<br>14.6 Train Workforce Members on Recognizing and Reporting Security Incidents |
| DA5 | 17.2 Establish and Maintain Contact Information for Reporting Security Incidents | 3.1 Establish and Maintain a Data Management Process<br>3.2 Establish and Maintain a Data Inventory<br>3.4 Enforce Data Retention<br>17.4 Establish and Maintain an Incident Response Process |

- DA4: CIS Controls v8.1 has no payment verification safeguard. Mapping is supporting only.

### Protect Your People

| CSSF | Primary | Supporting |
| --- | --- | --- |
| PE1 | 14.1 Establish and Maintain a Security Awareness Program<br>14.2 Train Workforce Members to Recognize Social Engineering Attacks<br>14.6 Train Workforce Members on Recognizing and Reporting Security Incidents<br>14.9 Conduct Role-Specific Security Awareness and Skills Training | 14.3 Train Workforce Members on Authentication Best Practices<br>14.4 Train Workforce on Data Handling Best Practices<br>14.5 Train Workforce Members on Causes of Unintentional Data Exposure<br>14.7 Train Workforce on How to Identify and Report if Their Enterprise Assets are Missing Security Updates<br>14.8 Train Workforce on the Dangers of Connecting to and Transmitting Enterprise Data Over Insecure Networks<br>17.3 Establish and Maintain an Enterprise Process for Reporting Incidents |
| PE2 | 17.4 Establish and Maintain an Incident Response Process<br>17.7 Conduct Routine Incident Response Exercises | 17.5 Assign Key Roles and Responsibilities<br>17.6 Define Mechanisms for Communicating During Incident Response<br>17.8 Conduct Post-Incident Reviews<br>17.9 Establish and Maintain Security Incident Thresholds |
| PE3 | 6.1 Establish an Access Granting Process<br>6.2 Establish an Access Revoking Process | 5.1 Establish and Maintain an Inventory of Accounts<br>5.3 Disable Dormant Accounts<br>14.1 Establish and Maintain a Security Awareness Program |
| PE4 | 3.6 Encrypt Data on End-User Devices<br>4.11 Enforce Remote Wipe Capability on Portable End-User Devices | 4.1 Establish and Maintain a Secure Configuration Process<br>4.3 Configure Automatic Session Locking on Enterprise Assets<br>4.5 Implement and Manage a Firewall on End-User Devices<br>4.10 Enforce Automatic Device Lockout on Portable End-User Devices<br>4.12 Separate Enterprise Workspaces on Mobile End-User Devices<br>12.7 Ensure Remote Devices Use a VPN and are Connecting to an Enterprise's AAA Infrastructure<br>14.8 Train Workforce on the Dangers of Connecting to and Transmitting Enterprise Data Over Insecure Networks |

### Protect Your Partnerships

| CSSF | Primary | Supporting |
| --- | --- | --- |
| PA1 | 15.1 Establish and Maintain an Inventory of Service Providers<br>15.2 Establish and Maintain a Service Provider Management Policy<br>15.3 Classify Service Providers<br>15.5 Assess Service Providers<br>15.6 Monitor Service Providers | 15.4 Ensure Service Provider Contracts Include Security Requirements<br>15.7 Securely Decommission Service Providers |
| PA2 | 6.1 Establish an Access Granting Process<br>6.2 Establish an Access Revoking Process<br>6.8 Define and Maintain Role-Based Access Control | 5.3 Disable Dormant Accounts<br>6.3 Require MFA for Externally-Exposed Applications<br>6.4 Require MFA for Remote Network Access<br>15.6 Monitor Service Providers |
| PA3 | None | 13.9 Deploy Port-Level Access Control |
| PA4 | None | 15.3 Classify Service Providers<br>15.5 Assess Service Providers<br>15.7 Securely Decommission Service Providers |
| PA5 | 15.4 Ensure Service Provider Contracts Include Security Requirements | 15.2 Establish and Maintain a Service Provider Management Policy<br>15.5 Assess Service Providers<br>15.7 Securely Decommission Service Providers |

- PA3: CIS Controls v8.1 gives limited coverage of physical security. Mapping is supporting only.
- PA4: CIS Controls v8.1 has no vendor concentration safeguard. Mapping is supporting only.

### Protect Your Uptime

| CSSF | Primary | Supporting |
| --- | --- | --- |
| UP1 | 13.1 Centralize Security Event Alerting<br>17.1 Designate Personnel to Manage Incident Handling<br>17.5 Assign Key Roles and Responsibilities | 8.11 Conduct Audit Log Reviews<br>10.7 Use Behavior-Based Anti-Malware Software<br>13.2 Deploy a Host-Based Intrusion Detection Solution<br>13.11 Tune Security Event Alerting Thresholds<br>17.3 Establish and Maintain an Enterprise Process for Reporting Incidents |
| UP2 | 11.1 Establish and Maintain a Data Recovery Process<br>11.5 Test Data Recovery | 11.2 Perform Automated Backups<br>11.4 Establish and Maintain an Isolated Instance of Recovery Data |
| UP3 | None | None |
| UP4 | None | 1.1 Establish and Maintain Detailed Enterprise Asset Inventory<br>2.1 Establish and Maintain a Software Inventory<br>3.8 Document Data Flows<br>12.4 Establish and Maintain Architecture Diagram(s)<br>15.1 Establish and Maintain an Inventory of Service Providers<br>15.3 Classify Service Providers |
| UP5 | 17.4 Establish and Maintain an Incident Response Process<br>17.5 Assign Key Roles and Responsibilities<br>17.6 Define Mechanisms for Communicating During Incident Response | 17.2 Establish and Maintain Contact Information for Reporting Security Incidents<br>17.8 Conduct Post-Incident Reviews |

- UP3: CIS Controls v8.1 does not address manual or degraded-mode operations. No mapping.
- UP4: CIS Controls v8.1 has no process dependency mapping safeguard. Mapping is supporting only.

## Safeguards to CSSF controls

### CIS Control 1: Inventory and Control of Enterprise Assets

CSSF touches 3 of 5 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 1.1 Establish and Maintain Detailed Enterprise Asset Inventory | GV3 | DV4, UP4 |
| 1.2 Address Unauthorized Assets | None | GV3 |
| 1.3 Use an Active Discovery Tool | None | GV3 |
| 1.4 Use Dynamic Host Configuration Protocol (DHCP) Logging to Update Enterprise Asset Inventory | None | None |
| 1.5 Use a Passive Asset Discovery Tool | None | None |

### CIS Control 2: Inventory and Control of Software Assets

CSSF touches 4 of 7 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 2.1 Establish and Maintain a Software Inventory | GV3 | DV4, ID5, UP4 |
| 2.2 Ensure Authorized Software is Currently Supported | DV4 | DV2 |
| 2.3 Address Unauthorized Software | None | ID5 |
| 2.4 Use Automated Software Inventory Tools | None | GV3 |
| 2.5 Allowlist Authorized Software | None | None |
| 2.6 Allowlist Authorized Libraries | None | None |
| 2.7 Allowlist Authorized Scripts | None | None |

### CIS Control 3: Data Protection

CSSF touches 13 of 14 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 3.1 Establish and Maintain a Data Management Process | None | DA3, DA5 |
| 3.2 Establish and Maintain a Data Inventory | DA3, GV3 | DA5 |
| 3.3 Configure Data Access Control Lists | DA3 | ID5 |
| 3.4 Enforce Data Retention | None | DA5 |
| 3.5 Securely Dispose of Data | None | None |
| 3.6 Encrypt Data on End-User Devices | DA2, PE4 | None |
| 3.7 Establish and Maintain a Data Classification Scheme | DA3 | GV2 |
| 3.8 Document Data Flows | None | DA3, UP4 |
| 3.9 Encrypt Data on Removable Media | None | DA2 |
| 3.10 Encrypt Sensitive Data in Transit | DA2 | None |
| 3.11 Encrypt Sensitive Data at Rest | DA2 | None |
| 3.12 Segment Data Processing and Storage Based on Sensitivity | None | DA3, NW3 |
| 3.13 Deploy a Data Loss Prevention Solution | None | DA3 |
| 3.14 Log Sensitive Data Access | None | DA3 |

### CIS Control 4: Secure Configuration of Enterprise Assets and Software

CSSF touches 10 of 12 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 4.1 Establish and Maintain a Secure Configuration Process | DV3 | PE4 |
| 4.2 Establish and Maintain a Secure Configuration Process for Network Infrastructure | DV3 | None |
| 4.3 Configure Automatic Session Locking on Enterprise Assets | None | PE4 |
| 4.4 Implement and Manage a Firewall on Servers | None | None |
| 4.5 Implement and Manage a Firewall on End-User Devices | None | PE4 |
| 4.6 Securely Manage Enterprise Assets and Software | None | DV3 |
| 4.7 Manage Default Accounts on Enterprise Assets and Software | None | DV3 |
| 4.8 Uninstall or Disable Unnecessary Services on Enterprise Assets and Software | None | DV3, NW1 |
| 4.9 Configure Trusted DNS Servers on Enterprise Assets | None | None |
| 4.10 Enforce Automatic Device Lockout on Portable End-User Devices | None | PE4 |
| 4.11 Enforce Remote Wipe Capability on Portable End-User Devices | PE4 | None |
| 4.12 Separate Enterprise Workspaces on Mobile End-User Devices | None | PE4 |

### CIS Control 5: Account Management

CSSF touches 6 of 6 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 5.1 Establish and Maintain an Inventory of Accounts | GV3, ID3 | PE3 |
| 5.2 Use Unique Passwords | None | ID1 |
| 5.3 Disable Dormant Accounts | ID3 | PA2, PE3 |
| 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts | ID2 | None |
| 5.5 Establish and Maintain an Inventory of Service Accounts | ID3 | GV3 |
| 5.6 Centralize Account Management | None | ID3 |

### CIS Control 6: Access Control Management

CSSF touches 7 of 8 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 6.1 Establish an Access Granting Process | PA2, PE3 | ID3 |
| 6.2 Establish an Access Revoking Process | PA2, PE3 | ID3 |
| 6.3 Require MFA for Externally-Exposed Applications | ID1 | PA2 |
| 6.4 Require MFA for Remote Network Access | ID1 | PA2 |
| 6.5 Require MFA for Administrative Access | ID1 | ID2 |
| 6.6 Establish and Maintain an Inventory of Authentication and Authorization Systems | None | GV3 |
| 6.7 Centralize Access Control | None | None |
| 6.8 Define and Maintain Role-Based Access Control | PA2 | DA3, ID2, ID3, ID5 |

### CIS Control 7: Continuous Vulnerability Management

CSSF touches 7 of 7 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 7.1 Establish and Maintain a Vulnerability Management Process | DV2 | None |
| 7.2 Establish and Maintain a Remediation Process | DV2 | None |
| 7.3 Perform Automated Operating System Patch Management | DV2 | None |
| 7.4 Perform Automated Application Patch Management | DV2 | DV5 |
| 7.5 Perform Automated Vulnerability Scans of Internal Enterprise Assets | None | DV2 |
| 7.6 Perform Automated Vulnerability Scans of Externally-Exposed Enterprise Assets | NW1 | DV2 |
| 7.7 Remediate Detected Vulnerabilities | DV2 | None |

### CIS Control 8: Audit Log Management

CSSF touches 10 of 12 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 8.1 Establish and Maintain an Audit Log Management Process | NW4 | None |
| 8.2 Collect Audit Logs | ID4, NW4 | None |
| 8.3 Ensure Adequate Audit Log Storage | NW4 | None |
| 8.4 Standardize Time Synchronization | None | ID4, NW4 |
| 8.5 Collect Detailed Audit Logs | None | ID4 |
| 8.6 Collect DNS Query Audit Logs | None | NW4 |
| 8.7 Collect URL Request Audit Logs | None | None |
| 8.8 Collect Command-Line Audit Logs | None | None |
| 8.9 Centralize Audit Logs | ID4, NW4 | None |
| 8.10 Retain Audit Logs | ID4, NW4 | None |
| 8.11 Conduct Audit Log Reviews | None | ID4, NW4, UP1 |
| 8.12 Collect Service Provider Logs | None | NW4 |

### CIS Control 9: Email and Web Browser Protections

CSSF touches 6 of 7 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 9.1 Ensure Use of Only Fully Supported Browsers and Email Clients | None | DV4 |
| 9.2 Use DNS Filtering Services | None | NW2 |
| 9.3 Maintain and Enforce Network-Based URL Filters | None | NW2 |
| 9.4 Restrict Unnecessary or Unauthorized Browser and Email Client Extensions | None | None |
| 9.5 Implement DMARC | NW2 | DA4 |
| 9.6 Block Unnecessary File Types | NW2 | None |
| 9.7 Deploy and Maintain Email Server Anti-Malware Protections | NW2 | None |

### CIS Control 10: Malware Defenses

CSSF touches 5 of 7 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 10.1 Deploy and Maintain Anti-Malware Software | DV1 | None |
| 10.2 Configure Automatic Anti-Malware Signature Updates | None | DV1 |
| 10.3 Disable Autorun and Autoplay for Removable Media | None | None |
| 10.4 Configure Automatic Anti-Malware Scanning of Removable Media | None | None |
| 10.5 Enable Anti-Exploitation Features | None | DV1 |
| 10.6 Centrally Manage Anti-Malware Software | DV1 | None |
| 10.7 Use Behavior-Based Anti-Malware Software | DV1 | UP1 |

### CIS Control 11: Data Recovery

CSSF touches 5 of 5 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 11.1 Establish and Maintain a Data Recovery Process | DA1, UP2 | GV2 |
| 11.2 Perform Automated Backups | DA1 | UP2 |
| 11.3 Protect Recovery Data | DA1 | None |
| 11.4 Establish and Maintain an Isolated Instance of Recovery Data | DA1 | UP2 |
| 11.5 Test Data Recovery | DA1, UP2 | None |

### CIS Control 12: Network Infrastructure Management

CSSF touches 6 of 8 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 12.1 Ensure Network Infrastructure is Up-to-Date | DV4 | None |
| 12.2 Establish and Maintain a Secure Network Architecture | NW3 | None |
| 12.3 Securely Manage Network Infrastructure | None | NW1 |
| 12.4 Establish and Maintain Architecture Diagram(s) | None | NW3, UP4 |
| 12.5 Centralize Network Authentication, Authorization, and Auditing (AAA) | None | None |
| 12.6 Use of Secure Network Management and Communication Protocols | None | None |
| 12.7 Ensure Remote Devices Use a VPN and are Connecting to an Enterprise's AAA Infrastructure | None | PE4 |
| 12.8 Establish and Maintain Dedicated Computing Resources for All Administrative Work | None | ID2 |

### CIS Control 13: Network Monitoring and Defense

CSSF touches 9 of 11 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 13.1 Centralize Security Event Alerting | UP1 | ID4 |
| 13.2 Deploy a Host-Based Intrusion Detection Solution | None | DV1, UP1 |
| 13.3 Deploy a Network Intrusion Detection Solution | None | None |
| 13.4 Perform Traffic Filtering Between Network Segments | NW3 | None |
| 13.5 Manage Access Control for Remote Assets | None | NW1 |
| 13.6 Collect Network Traffic Flow Logs | None | NW4 |
| 13.7 Deploy a Host-Based Intrusion Prevention Solution | None | DV1 |
| 13.8 Deploy a Network Intrusion Prevention Solution | None | None |
| 13.9 Deploy Port-Level Access Control | None | NW3, PA3 |
| 13.10 Perform Application Layer Filtering | None | NW5 |
| 13.11 Tune Security Event Alerting Thresholds | None | UP1 |

### CIS Control 14: Security Awareness and Skills Training

CSSF touches 9 of 9 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 14.1 Establish and Maintain a Security Awareness Program | PE1 | PE3 |
| 14.2 Train Workforce Members to Recognize Social Engineering Attacks | PE1 | DA4, NW2 |
| 14.3 Train Workforce Members on Authentication Best Practices | None | PE1 |
| 14.4 Train Workforce on Data Handling Best Practices | None | PE1 |
| 14.5 Train Workforce Members on Causes of Unintentional Data Exposure | None | PE1 |
| 14.6 Train Workforce Members on Recognizing and Reporting Security Incidents | PE1 | DA4 |
| 14.7 Train Workforce on How to Identify and Report if Their Enterprise Assets are Missing Security Updates | None | PE1 |
| 14.8 Train Workforce on the Dangers of Connecting to and Transmitting Enterprise Data Over Insecure Networks | None | PE1, PE4 |
| 14.9 Conduct Role-Specific Security Awareness and Skills Training | PE1 | None |

### CIS Control 15: Service Provider Management

CSSF touches 7 of 7 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 15.1 Establish and Maintain an Inventory of Service Providers | PA1 | GV3, UP4 |
| 15.2 Establish and Maintain a Service Provider Management Policy | PA1 | PA5 |
| 15.3 Classify Service Providers | PA1 | PA4, UP4 |
| 15.4 Ensure Service Provider Contracts Include Security Requirements | PA5 | PA1 |
| 15.5 Assess Service Providers | PA1 | PA4, PA5 |
| 15.6 Monitor Service Providers | PA1 | DV5, PA2 |
| 15.7 Securely Decommission Service Providers | None | PA1, PA4, PA5 |

### CIS Control 16: Application Software Security

CSSF touches 8 of 14 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 16.1 Establish and Maintain a Secure Application Development Process | None | NW5 |
| 16.2 Establish and Maintain a Process to Accept and Address Software Vulnerabilities | NW5 | None |
| 16.3 Perform Root Cause Analysis on Security Vulnerabilities | None | None |
| 16.4 Establish and Manage an Inventory of Third-Party Software Components | None | NW5 |
| 16.5 Use Up-to-Date and Trusted Third-Party Software Components | None | NW5 |
| 16.6 Establish and Maintain a Severity Rating System and Process for Application Vulnerabilities | NW5 | None |
| 16.7 Use Standard Hardening Configuration Templates for Application Infrastructure | None | None |
| 16.8 Separate Production and Non-Production Systems | None | DV5 |
| 16.9 Train Developers in Application Security Concepts and Secure Coding | None | None |
| 16.10 Apply Secure Design Principles in Application Architectures | None | None |
| 16.11 Use Vetted Modules or Services for Application Security Components | None | None |
| 16.12 Implement Code-Level Security Checks | None | NW5 |
| 16.13 Conduct Application Penetration Testing | None | NW5 |
| 16.14 Conduct Threat Modeling | None | None |

### CIS Control 17: Incident Response Management

CSSF touches 9 of 9 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 17.1 Designate Personnel to Manage Incident Handling | UP1 | GV1 |
| 17.2 Establish and Maintain Contact Information for Reporting Security Incidents | DA5 | UP5 |
| 17.3 Establish and Maintain an Enterprise Process for Reporting Incidents | None | PE1, UP1 |
| 17.4 Establish and Maintain an Incident Response Process | PE2, UP5 | DA5, GV4 |
| 17.5 Assign Key Roles and Responsibilities | UP1, UP5 | GV1, PE2 |
| 17.6 Define Mechanisms for Communicating During Incident Response | UP5 | PE2 |
| 17.7 Conduct Routine Incident Response Exercises | PE2 | None |
| 17.8 Conduct Post-Incident Reviews | None | PE2, UP5 |
| 17.9 Establish and Maintain Security Incident Thresholds | None | PE2 |

### CIS Control 18: Penetration Testing

CSSF touches 1 of 5 Safeguards.

| Safeguard | CSSF primary | CSSF supporting |
| --- | --- | --- |
| 18.1 Establish and Maintain a Penetration Testing Program | None | None |
| 18.2 Perform Periodic External Penetration Tests | None | NW5 |
| 18.3 Remediate Penetration Test Findings | None | None |
| 18.4 Validate Security Measures | None | None |
| 18.5 Perform Periodic Internal Penetration Tests | None | None |

[Back to crosswalks](README.md)
