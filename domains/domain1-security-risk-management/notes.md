# Domain 1 — Security and Risk Management

**Exam Weight: 16%** (Largest domain — highest priority)

---

## 1.1 CIA Triad and Core Concepts

### CIA Triad
| Component | Definition | Controls |
|---|---|---|
| **Confidentiality** | Prevent unauthorized disclosure | Encryption, access control, need-to-know, least privilege |
| **Integrity** | Prevent unauthorized modification | Hashing, digital signatures, version control, audit logs |
| **Availability** | Reliable, timely access when needed | Redundancy, fault tolerance, backups, DR plans |

### Opposite: DAD Triad
- **D**isclosure (violates Confidentiality)
- **A**lteration (violates Integrity)
- **D**estruction (violates Availability)

### IAAA Model (Requirements for Accountability)
1. **Identification** — User claims an identity (username, badge)
2. **Authentication** — Proof of that identity (password, biometric)
3. **Authorization** — What the authenticated user is allowed to do
4. **Accountability** — Logging and audit trail linking actions to identities

---

## 1.2 Security Governance

### Security Roles and Responsibilities
| Role | Responsibility |
|---|---|
| Senior Management (CEO, Board) | Ultimate accountability; own risk; approve policy |
| CISO / CSO | Day-to-day accountability; security program management |
| Security Officer | Implements security program |
| Data Owner | Classifies data; determines access requirements |
| Data Custodian | Implements controls; maintains/protects data |
| User | Follows policy; reports incidents |
| Auditor | Independent review and assessment |

### ISO/Chief Information Security Officer Responsibilities
- Communicate risk to senior management
- Provide leadership for security awareness
- Ensure written security products are completed
- Operate CIRT (Computer Incident Response Team)
- Report to as high a level as possible (C-suite ideally)

### Due Care vs. Due Diligence
| Concept | Definition | Example |
|---|---|---|
| **Due Care** | Doing what a reasonable person would do; taking action | Installing patches, having a DR plan |
| **Due Diligence** | Researching to understand risks before acting | Conducting risk assessment before deployment |

> "Due diligence = understanding the threats; Due care = doing something about them"

### Corporate Liability (SOX)
- **SOX Section 302**: CEO/CFO personally liable if financial reports are incorrect
- **SOX Section 404**: Internal controls over financial reporting must be documented
- **COSO**: Framework for SOX 404 compliance

---

## 1.3 Security Policy Hierarchy

```
Policy (strategic — WHY)
    ↓
Standards (mandatory rules — WHAT)
    ↓
Procedures (step-by-step — HOW)
    ↓
Guidelines (recommended, not mandatory)
    ↓
Baselines (minimum acceptable configuration)
```

### Control Frameworks
| Framework | Purpose |
|---|---|
| **NIST SP 800-53** | Security controls for federal systems |
| **ISO 27001** | ISMS standard — certification available |
| **ISO 27002** | Security control guidelines (14 areas, more granular) |
| **COBIT** | IT governance; bridges IT and business objectives |
| **ITIL** | IT service management best practices |
| **PCI DSS** | Payment card security standard |
| **SOC 2** | Service organization security, availability, confidentiality |

---

## 1.4 Risk Management

### Key Terminology
| Term | Definition |
|---|---|
| **Threat** | Potential to cause damage or harm |
| **Vulnerability** | Weakness that a threat can exploit |
| **Risk** | Likelihood × Impact (probability a threat exploits a vulnerability) |
| **Threat Agent** | Entity that carries out a threat |
| **Exposure** | Degree of loss if threat is realized |
| **Safeguard/Control** | Countermeasure to reduce risk |
| **Residual Risk** | Risk remaining after controls are applied |

> Risk = Threat × Vulnerability × Asset Value

### Risk Assessment Process (NIST SP 800-30)
1. **Prepare** for assessment (define purpose, scope)
2. **Conduct** assessment (ID threats, vulnerabilities, likelihood, impact)
3. **Communicate** results to stakeholders
4. **Maintain** assessment (review regularly)

### Risk Response Options (MATA)
| Response | Description |
|---|---|
| **Mitigate** | Reduce risk by implementing controls |
| **Accept** | Acknowledge and accept residual risk |
| **Transfer** | Pass risk to another party (insurance, contracts) |
| **Avoid** | Eliminate the activity causing the risk |

> Organizations **own** the risk — you can transfer financial consequences but not responsibility

### Quantitative Risk Analysis
- **SLE** = Asset Value × Exposure Factor (EF)
- **ALE** = SLE × ARO
- **ARO** = Annualized Rate of Occurrence (frequency of threat per year)
- See `formulas-reference.md` for worked examples

### Qualitative Risk Analysis
- Uses words (High/Medium/Low) or ratings (1–5) instead of dollar values
- Involves subject matter expert opinions
- Results in risk matrix / heat map
- Less precise but faster; good for prioritizing focus areas
- **HYBRID approach** most common — combine both

### Types of Risk
| Type | Description |
|---|---|
| Inherent Risk | Raw risk with no controls in place |
| Residual Risk | Risk remaining after controls applied |
| Control Risk | Chance controls will fail to prevent/detect error |
| Detection Risk | Chance auditors miss errors that exist |
| Total/Audit Risk | Inherent × Control × Detection |

### Risk Frameworks
- **ISO 27005** — Risk management for information security
- **NIST RMF** — NIST Risk Management Framework (6 steps: Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor)
- **FAIR** — Factor Analysis of Information Risk (quantitative)
- **OCTAVE** — Operationally Critical Threat, Asset, and Vulnerability Evaluation

---

## 1.5 Controls

### Control Categories (Type)
| Category | Description | Examples |
|---|---|---|
| **Administrative** | Policies, procedures, people | Security awareness training, background checks, hiring policy |
| **Technical (Logical)** | Technology-based | Firewalls, IDS/IPS, encryption, access control lists |
| **Physical** | Tangible/environmental | Fences, locks, guards, CCTV |

### Control Purposes (Function)
| Function | Description | Example |
|---|---|---|
| **Directive** | Specify acceptable behavior | Security policy, acceptable use policy |
| **Deterrent** | Discourage violations | Warning banners, visible cameras |
| **Preventive** | Prevent incidents | Firewall, door lock, background check |
| **Compensating** | Alternative when primary fails | Manual review when automated system fails |
| **Detective** | Identify incidents | IDS, audit logs, CCTV review |
| **Corrective** | Restore after incident | Backups, incident response |
| **Recovery** | Return to normal operations | Disaster recovery plan |

> Functional order: **Deterrence → Denial → Detection → Delay**

> Control cost should be less than the value of the asset protected

### M of N Control
Requires a minimum of M agents out of N total to complete a sensitive task.
Example: 3 of 8 key custodians needed to recover an escrow key.

---

## 1.6 Security Awareness and Training

- **Awareness** — Broad; change behavior and culture (posters, videos)
- **Training** — Skill-specific; teaches how to do something (hands-on)
- **Education** — Deep theoretical understanding (degrees, certifications)

> Security is **everyone's responsibility**, but management sets the tone.

---

## 1.7 Intellectual Property Laws

| Type | Description | Duration |
|---|---|---|
| **Patent** | Grants exclusive rights to an invention | 20 years from application |
| **Copyright** | Protects expression of ideas (not ideas themselves) | Life of author + 70 years |
| **Trademark** | Words, symbols, logos identifying a product/brand | 10 years (renewable) |
| **Trade Secret** | Proprietary info giving competitive advantage | No registration; unlimited if secret kept |

- **Wassenaar Arrangement** — International agreement on dual-use goods and cryptographic export controls

---

## 1.8 Key Regulations and Laws

| Law | Focus |
|---|---|
| **SOX (2002)** | Financial reporting integrity, executive accountability |
| **HIPAA (1996)** | Health information privacy and security |
| **HITECH (2009)** | Updated HIPAA, added breach notification requirements |
| **GLBA** | Financial data privacy (Gramm-Leach-Bliley Act) |
| **FERPA** | Student education records privacy |
| **GDPR (2018)** | EU personal data protection; replaced Safe Harbor |
| **PCI DSS** | Payment card data security (not a law, but contractual) |
| **ITAR (1976)** | Controls export of defense and military articles |
| **CFAA (1986)** | Computer Fraud and Abuse Act — unauthorized access |
| **CALEA (1994)** | Wiretap capability required for law enforcement |
| **Fourth Amendment** | Basis for privacy rights in the US |
| **Privacy Act 1974** | Protects PII on federal government databases |
| **ECPA (1986)** | Electronic Communications Privacy Act — eavesdropping prohibition |

### GDPR Key Principles (Seven Tenets)
1. Notice — inform subjects data is collected
2. Choice — don't disclose without consent
3. Onward Transfer — inform who collects data
4. Security — keep data secure
5. Data Integrity — use only for stated purpose
6. Access — allow subjects to view/correct their data
7. Enforcement — accountability mechanism

> GDPR: takes OPT-IN approach; strong anti-spam rules; member states may add laws

---

## 1.9 ISC2 Code of Ethics

Canon priority order matters on the exam:
1. **Protect society**, the commonwealth, and the infrastructure
2. **Act honorably**, honestly, justly, responsibly, and legally
3. **Provide diligent** and competent service to principals
4. **Advance and protect** the profession

> "Just because something is legal doesn't make it ethical."

### Internet Advisory Board (IAB) Ethics
- Access to internet is a privilege
- Gaining unauthorized access is unethical
- Destroying integrity, wasting resources, compromising privacy are unethical

---

## 1.10 Business Continuity Planning (BCP)

### BCP Lifecycle
1. **Scope and Plan Initiation** — define scope, resources, management buy-in
2. **Business Impact Analysis (BIA)** — identify critical processes and impact of disruption
3. **BCP Development** — create continuity strategy based on BIA
4. **Testing** — validate the plan works
5. **Plan Approval and Implementation** — management signs off
6. **Ongoing Maintenance** — review at least annually

### Business Impact Analysis (BIA)
- Goal: Document impact of disruptive events on the business
- Identifies: Critical IT resources, Maximum Tolerable Downtime (MTD)
- Quantitative loss: revenue, repair costs
- Qualitative loss: competitive edge, reputation
- Output: Recovery time/point objectives, prioritization

### Key BCP/DRP Metrics
- **RTO** — How quickly a system must be restored
- **RPO** — How much data you can afford to lose
- **MTD** — Maximum time business can survive without the system
- **RTO must be less than MTD**

### Administrative Controls for Personnel Security
| Control | Purpose |
|---|---|
| Separation of Duties | No single person has full control; prevents fraud |
| Dual Control | Two people needed to complete task |
| Two-Man Rule | Two persons review each other's work |
| Least Privilege | Minimum rights for minimum time |
| Need to Know | Only access required for job function |
| Rotation of Duties | Limit time in role; reduces fraud |
| Mandatory Vacations | Required annual leave; allows investigation (min 1 week) |

---

## 1.11 Employment Practices

- Staff members pose greater threat than external actors (insider threat)
- Background checks are a **mitigation** control
- Exit interviews are critical — both voluntary and involuntary terminations
- NDA, non-compete, and acceptable use agreements at hire

---

## 1.12 2024 Exam Updates (Domain 1)

- **Five Pillars** added: CIA + **Authenticity** + **Non-repudiation**
- **Supply Chain Risk Management (SCRM)** — new emphasis; third-party risk, vendor due diligence, secure acquisition practices
- **Threat modeling methodologies**: STRIDE, DREAD, PASTA, Attack Trees — know all four
- **NIST CSF 2.0** references updated
- Privacy by Design principles added to scope

## Key Takeaways for Exam

- Management owns risk; security team manages it
- Controls cost should never exceed asset value
- Risk cannot be eliminated — only reduced to acceptable level
- Due care = action; due diligence = investigation
- GDPR replaced Safe Harbor (EU-US data transfer framework)
- ISC2 ethics canon: Society > Honesty > Client > Profession (order matters!)
- BCP is proactive; DRP is reactive
