# Domain 2 — Asset Security

**Exam Weight: 10%**

---

## 2.1 Data Classification

### Why Classify?
- Ensures appropriate level of protection based on sensitivity
- Guides controls selection and data handling
- Helps comply with regulations (GDPR, HIPAA, etc.)

### Government Classification Levels (Highest → Lowest)
| Level | Description |
|---|---|
| **Top Secret** | Serious damage to national security if disclosed |
| **Secret** | Serious damage; less severe than Top Secret |
| **Confidential** | Damage to national security |
| **Unclassified** | No sensitivity; public |

### Commercial Classification Levels
| Level | Description |
|---|---|
| **Confidential** | Most sensitive internal data (trade secrets, HR records) |
| **Private** | Personal employee/customer data |
| **Sensitive** | Data requiring extra care (financial records) |
| **Public** | No harm if disclosed |

### Classification Roles
| Role | Responsibility |
|---|---|
| **Data Owner** | Classifies data; determines who has access; accepts risk |
| **Data Custodian** | Implements controls specified by owner; day-to-day maintenance |
| **System Owner** | Owns the system processing the data |
| **User** | Handles data per policy |

> **Costs are NOT a factor in classifying data** — but ARE a factor in selecting controls.

---

## 2.2 Data Lifecycle

```
Create → Store → Use → Share → Archive → Destroy
```

| Phase | Key Concerns | Controls |
|---|---|---|
| Create | Proper classification at creation | Labeling, watermarking |
| Store | Protection at rest | Encryption (AES-256 for sensitive), access control |
| Use | Protection in use | DLP, screen guards, clean desk |
| Share | Protection in transit | TLS/SSL, S/MIME, PGP |
| Archive | Long-term retention | Integrity checks, secure storage |
| Destroy | Ensure no remanence | Secure deletion, degaussing, physical destruction |

### Data States
| State | Description | Controls |
|---|---|---|
| **Data at Rest** | Stored on disk, DB, backup media | Encryption (AES-256), access controls |
| **Data in Transit** | Moving across network | TLS, IPSec, VPN |
| **Data in Use** | Being processed in RAM/CPU | Memory protection, trusted execution |

> RAM contains "data in use"

---

## 2.3 Data Handling and Policies

### Data Policy Components
- Who will have access to data?
- How is data to be secured?
- How long is data to be retained?
- What method(s) to dispose of data?
- Does data need to be encrypted?
- What is the appropriate use of the data?

### Record Retention
- Driven by legal, regulatory, and business requirements — not IT preference
- Different data types have different retention requirements (e.g., financial: 7 years, medical: varies by state)
- Disposal procedures must be documented

### Data Remanence
Data left on media after deletion. Mitigations:
- **Clearing** — Overwrite data (suitable for reuse in same org)
- **Purging/Sanitizing** — More thorough removal (degaussing, cryptographic erase); for reuse outside org
- **Destruction** — Physical destruction (shredding, incineration, melting); for highly sensitive data

**NIST SP 800-88** — Guidelines for media sanitization

### Removable Media
- Use **AES-256** encryption on removable media to protect against loss
- Label all media with classification level
- Never use media classified at higher level for lower-classified data

---

## 2.4 Privacy

### Personally Identifiable Information (PII)
- **NIST SP 800-122**: PII = any information that can identify a person (SSN, name, DOB, biometrics, etc.)
- PII must be protected with appropriate controls
- Only use data for the purpose for which it was collected

### Privacy Frameworks

#### GDPR (EU — 2018)
- Replaces EU Data Protection Directive and Safe Harbor
- OPT-IN approach for data collection
- Right to be forgotten
- Data Protection Officer (DPO) required for certain organizations
- 72-hour breach notification requirement
- Applies to any org processing EU resident data regardless of where org is located

#### OECD Privacy Principles (1980)
1. Collection Limitation
2. Data Quality
3. Purpose Specification
4. Use Limitation
5. Security Safeguards
6. Openness
7. Individual Participation
8. Accountability

#### US-EU Safe Harbor (replaced by Privacy Shield, then EU-US Data Privacy Framework)
- Bridged differences between US and EU privacy approaches
- US organizations processing EU data must comply with stricter EU rules

#### US Privacy Act (1974)
- Protects PII on federal government databases
- Basis: Fourth Amendment privacy rights

---

## 2.5 Asset Management

### IT Asset Management (ITAM)
- Full lifecycle management of IT assets (hardware, software, data)
- **CMDB** (Configuration Management Database) — holds relationships between system components
  - Tracks: incidents, problems, known errors, changes, releases
  - Single repository; organizationally aligned; scalable

### Proper Asset Management Requires
1. **Inventory Management** — account for all assets
2. **Configuration Management** — baseline + patching
3. **Change Management** — controlled changes to assets

### Encryption Requirements for Media
- Classify all media that contains data
- Prevent reuse of public media for sensitive data
- Removable media with sensitive data → always encrypt

---

## 2.6 Data Ownership vs. Handling

### US vs. EU Data Handling
- **US Organization = Data Processor** when they classify and handle EU data
- **EU Company = Data Controller** typically when determining processing purposes

### HITECH Act (2009)
- Amended HIPAA
- Business Associates (BAs) directly subject to HIPAA enforcement
- Required written Business Associate Agreements (BAAs)
- Introduced breach notification requirements

---

## 2.7 Scoping and Tailoring

### Scoping
- Determining which controls are applicable to the environment
- Eliminates irrelevant controls

### Tailoring
- Adjusting standard controls for the specific organization
- Can add procedures or details to better meet risk management needs
- Can supplement — adding steps to adequately cover specific risk
- Can restrict — removing controls that don't apply

---

## 2.8 Standards Selection (Relevant NIST Publications)

| Publication | Topic |
|---|---|
| NIST SP 800-14 | GAPP — generally accepted principles for securing IT |
| NIST SP 800-18 | Developing security plans |
| NIST SP 800-27 | Baseline for security (5 lifecycle phases) |
| NIST SP 800-88 | Guidelines for media sanitization |
| NIST SP 800-122 | Defining and protecting PII |
| NIST SP 800-137 | Continuous monitoring |
| NIST SP 800-145 | Cloud computing definition |

---

## Key Takeaways for Exam

- Data owner **classifies**; data custodian **protects**
- Costs are NOT used to classify data (only to select controls)
- AES-256 is the standard for sensitive data at rest
- NIST SP 800-88 = media sanitization/disposal guidance
- GDPR opt-in, right to erasure, 72-hour breach notification
- PII definition (NIST 800-122): any info that can trace a person's identity
- Data in RAM = data in use
- Record retention is driven by legal/regulatory requirements
