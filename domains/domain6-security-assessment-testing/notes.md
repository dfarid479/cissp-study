# Domain 6 — Security Assessment and Testing

**Exam Weight: 12%**

---

## 6.1 Security Assessment Types

### Vulnerability Assessment
- Identifies and prioritizes vulnerabilities in systems/networks
- Does NOT exploit vulnerabilities — only finds them
- Output: list of vulnerabilities with severity ratings
- Tools: Nessus, Qualys, OpenVAS, Rapid7

### Penetration Testing
- Actually attempts to exploit vulnerabilities to prove impact
- Simulates real attacker behavior
- Requires **written authorization** before starting — always
- Output: findings, exploits demonstrated, remediation recommendations
- 4 stages: **Planning → Discovery → Attack → Reporting**

### Red/Blue/Purple Team
| Team | Role |
|---|---|
| **Red Team** | Attackers; simulate adversary; external/stealthy |
| **Blue Team** | Defenders; has knowledge of the org; frequent/cheaper |
| **Purple Team** | Collaboration between Red and Blue for improvement |
| **White Team** | Manages the exercise; knows both sides |

### Pen Test Knowledge Levels
| Type | Tester Knowledge | Simulates |
|---|---|---|
| **Black Box** | No prior knowledge | External attacker |
| **Gray Box** | Partial knowledge | Insider threat / compromised user |
| **White Box** | Full knowledge (architecture, code) | Developer/insider |

---

## 6.2 Penetration Testing Methodology

### Phases
1. **Planning** — Define scope, rules of engagement, authorization, goals
2. **Discovery / Reconnaissance** — Gather information (OSINT, scanning, enumeration)
3. **Attack / Exploitation** — Attempt to exploit discovered vulnerabilities
4. **Reporting** — Document findings, impact, and remediation steps

### Reconnaissance Types
- **Passive** — Gather info without touching target (OSINT, WHOIS, DNS records, social media)
- **Active** — Directly interact with target (port scanning, ping sweeps)

### Common Pen Test Techniques
| Technique | Description |
|---|---|
| Port scanning | Identify open ports/services (nmap) |
| War dialing | Scan phone numbers for modems |
| War driving | Identify wireless APs while driving |
| Sniffing | Capture network packets |
| Social engineering | Manipulate people to reveal info |
| Dumpster diving | Physical search of discarded materials |
| Password attacks | Brute force, dictionary, credential stuffing |
| Exploitation | Use known exploits against vulnerabilities |

---

## 6.3 Vulnerability Scanning

### Types
- **Network-based scan** — Remotely discovers open ports, services, CVEs
- **Host-based scan** — Agent installed on host; deeper visibility (patch levels, config)
- **Database scan** — Checks for DB vulnerabilities, misconfigurations
- **Web application scan** — DAST (Dynamic Application Security Testing)

### Vulnerability Scoring
- **CVSS** (Common Vulnerability Scoring System) — 0–10 scale
  - 0–3.9: Low | 4–6.9: Medium | 7–8.9: High | 9–10: Critical
- **CVE** (Common Vulnerabilities and Exposures) — Unique IDs for vulnerabilities
- **NVD** (National Vulnerability Database) — NIST-maintained CVE database

---

## 6.4 Auditing

### Types of Audits
| Type | Description |
|---|---|
| **Internal Audit** | Performed by org's own auditors |
| **External Audit** | Independent third-party auditors |
| **Third-party Audit** | Organization audited by their clients or regulators |
| **Compliance Audit** | Verify adherence to specific regulations/standards |
| **Operational Audit** | Review effectiveness of processes |
| **Financial Audit** | Review financial statements/controls |

### SOC Reports (Service Organization Controls)
| Report | Scope | Audience |
|---|---|---|
| **SOC 1** | Financial reporting controls | Financial auditors |
| **SOC 2** | Security, availability, processing integrity, confidentiality, privacy | Customers/management |
| **SOC 3** | Same as SOC 2; public report | General public |
| **SOC 2 Type I** | Point-in-time snapshot | Confirms controls exist |
| **SOC 2 Type II** | Over a period (6–12 months) | Confirms controls are effective |

---

## 6.5 Security Testing Methods

### Code Review / Static Analysis
- **SAST** (Static Application Security Testing) — Analyzes source code without executing
- Finds: injection flaws, hardcoded credentials, logic errors, buffer overflows
- Best done during development

### Dynamic Analysis
- **DAST** (Dynamic Application Security Testing) — Tests running application
- Black-box testing from attacker's perspective
- Fuzzing: sending unexpected/random input to find crashes/vulnerabilities

### Log Review
- Review system, application, and security logs for anomalies
- Audit logs must be protected from modification
- Log aggregation via SIEM for correlation

### Synthetic Transactions
- Simulated transactions to test system behavior
- Verify performance and functional requirements

### Breach Attack Simulation (BAS)
- Automated tools continuously simulate attacks
- Tests effectiveness of existing controls
- More frequent than pen tests

---

## 6.6 Security Metrics

### Key Performance Indicators (KPIs)
| Metric | What It Measures |
|---|---|
| Mean Time to Detect (MTTD) | How quickly threats are detected |
| Mean Time to Respond (MTTR) | How quickly incidents are handled |
| Patch compliance rate | % of systems with current patches |
| Vulnerability remediation time | How fast vulnerabilities are fixed |
| Training completion rate | % of staff who completed security training |
| False positive rate | IDS/SIEM alert quality |

---

## 6.7 Risk Assessment Process

### NIST SP 800-30 Risk Assessment Steps
1. **Prepare** — Define purpose, scope, assumptions, constraints
2. **Conduct** — ID threat sources, vulnerabilities, likelihood, magnitude, risk
3. **Communicate** — Share results with decision makers
4. **Maintain** — Regularly update assessment

### Risk Assessment Approaches
| Approach | Method | Output |
|---|---|---|
| Qualitative | Scenarios, expert judgment | Risk ratings (H/M/L) |
| Quantitative | Formulas (SLE, ALE) | Dollar values |
| Hybrid | Combination | Most common |

---

## 6.8 Software Testing Types

| Test Type | Description |
|---|---|
| **Unit Testing** | Test individual components/functions |
| **Integration Testing** | Test interaction between modules |
| **System Testing** | Test complete system behavior |
| **Regression Testing** | Confirm fixes didn't break other things |
| **Acceptance Testing** | Verify meets user requirements (UAT) |
| **Stress/Load Testing** | Test behavior under high load |
| **Security Testing** | Identify security vulnerabilities |

---

## 6.9 IDS/IPS Detection Methods

### Signature-Based (Knowledge-Based)
- Compares traffic against database of known attack signatures
- High accuracy for known attacks; misses novel attacks
- Requires regular signature updates

### Anomaly-Based (Behavioral/Statistical)
- Establishes normal baseline; alerts on deviations
- Detects novel/zero-day attacks
- Higher false positive rate during initial tuning

### IDS vs. IPS
| Feature | IDS | IPS |
|---|---|---|
| Mode | Passive (monitor only) | Inline (active) |
| Response | Alert | Block + Alert |
| Network impact | None | Potential latency |
| False positive risk | Low operational risk | Can block legitimate traffic |

### Network vs. Host-Based
| Type | Location | Detects |
|---|---|---|
| NIDS/NIPS | Network segment | Network-level attacks |
| HIDS/HIPS | Host endpoint | Host-level attacks, file changes |

---

## 6.10 Continuous Monitoring

- **NIST SP 800-137** — Information security continuous monitoring
- Process: Define → Establish → Implement → Analyze/Report → Respond → Review/Update
- Goal: Maintain ongoing situational awareness of security posture
- Tools: SIEM, vulnerability scanners, log aggregators, UEBA

---

## Key Takeaways for Exam

- Pen testing ALWAYS requires written authorization first
- Vulnerability assessment finds weaknesses; pen test exploits them
- Black box = no knowledge; white box = full knowledge
- SOC 2 Type II > Type I (covers period, not just point in time)
- Red team = attackers; blue team = defenders
- CVSS 0–10; 9+ = Critical
- Anomaly-based IDS detects new attacks; signature-based misses them
- IPS is inline; IDS is passive — IPS can block legitimate traffic (false positive risk)
- Continuous monitoring: NIST SP 800-137
- Fuzzing = random inputs to find crashes
