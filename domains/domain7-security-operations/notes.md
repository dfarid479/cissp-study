# Domain 7 — Security Operations

**Exam Weight: 13%**

---

## 7.1 Incident Response

### Incident Response Lifecycle (NIST SP 800-61)
1. **Preparation** — IR policy, team, tools, playbooks
2. **Detection and Analysis** — Identify and confirm incident
3. **Containment** — Limit damage and spread
4. **Eradication** — Remove threat (malware, attacker access)
5. **Recovery** — Restore systems to normal operations
6. **Post-Incident Activity** — Lessons learned, documentation

> Mnemonic: **P-D-C-E-R-L** (Preparation, Detection, Containment, Eradication, Recovery, Lessons)

### IR Team Roles
| Role | Responsibility |
|---|---|
| IR Manager | Oversee IR process |
| Incident Handler | Execute IR steps |
| Legal/Compliance | Determine notification obligations |
| HR | Manage personnel issues |
| Communications | Manage internal/external messaging |
| Executive | Business decisions and approval |

### Types of Incidents
- **Security event** — Observable occurrence (normal or abnormal)
- **Security incident** — Event that violates security policy or causes harm
- **Data breach** — Unauthorized acquisition/disclosure of sensitive data
- **Disaster** — Event requiring DR plan activation

---

## 7.2 Digital Forensics

### Chain of Custody
- Documentation of evidence from collection to court
- Must be unbroken for evidence to be admissible
- Includes: who handled it, when, what was done

### Order of Volatility (Collect most volatile first)
1. CPU registers, cache
2. RAM (main memory)
3. Swap/page file
4. Network connections
5. Running processes
6. Disk (hard drive, SSD)
7. Remote logs
8. Backups/archives

> Always capture volatile data first — it disappears when power is lost.

### Forensic Principles
- **Acquire** — Make a forensic image (bit-for-bit copy); never work on originals
- **Authenticate** — Hash the image (MD5, SHA-256) to verify integrity
- **Analyze** — Work on copy only
- **Report** — Document findings and methodology

### Forensic Concepts
| Concept | Description |
|---|---|
| **Write blocker** | Hardware/software preventing writes to evidence media |
| **Forensic image** | Bit-for-bit copy of storage media |
| **Hash verification** | Proves image matches original (integrity) |
| **Slack space** | Unused space in file allocation units; may contain residual data |
| **Metadata** | File timestamps, author info, GPS data in photos |
| **Steganography** | Hidden data within files |

### Legal Considerations
- **Search and seizure** — May require warrant depending on context
- **Admissibility** — Evidence must be collected properly to be used in court
- **Privacy laws** — ECPA, GDPR affect what can be collected
- **Fourth Amendment** — Protection against unreasonable search (US government)

---

## 7.3 Logging and Monitoring

### Types of Logs
| Log Type | Contains |
|---|---|
| System logs | OS events, reboots, errors |
| Application logs | Application-specific events |
| Security logs | Auth events, access control, policy violations |
| Network logs | Firewall rules, traffic flows, IDS alerts |
| Audit logs | Record of user actions |

### Syslog Severity Levels (0–7)
| Level | Severity |
|---|---|
| 0 | Emergency |
| 1 | Alert |
| 2 | Critical |
| 3 | Error |
| 4 | Warning |
| 5 | Notice |
| 6 | Informational |
| 7 | Debug |

### Log Management
- **Centralized logging** — All logs to SIEM; harder to tamper with
- **Log rotation** — Archive logs; prevent disk exhaustion
- **Time synchronization** — NTP required for accurate timestamps; inconsistent timestamps = sign of tampering
- **Modified logs** — Often indicate intrusion or malicious intent
- **Log retention** — Driven by compliance requirements (HIPAA, PCI, SOX)

### SIEM (Security Information and Event Management)
- Aggregates logs from multiple sources
- Correlates events to detect threats
- Provides centralized alerting, dashboards, forensic capability
- Examples: Splunk, IBM QRadar, Microsoft Sentinel

### NetFlow
- Cisco feature for collecting IP network traffic statistics
- Provides: source/destination, bytes transferred, ports, protocol
- Used for: traffic analysis, anomaly detection, capacity planning

---

## 7.4 Security Operations Center (SOC)

### SOC Functions
- Continuous 24/7 monitoring
- Alert triage and investigation
- Incident escalation and response
- Threat intelligence integration
- Reporting and metrics

### SOC Tiers
| Tier | Role |
|---|---|
| Tier 1 | Alert monitoring; initial triage |
| Tier 2 | Incident investigation and analysis |
| Tier 3 | Advanced analysis; threat hunting; malware RE |

---

## 7.5 Configuration and Change Management

### Configuration Management
- **Baseline** — Approved, known-good configuration for a system type
- **CMDB** — Configuration Management Database; tracks all CI relationships
- **Drift** — When actual configuration deviates from baseline

### Change Management Process
1. Submit change request
2. Review and approval (CAB — Change Advisory Board)
3. Testing in non-production
4. Scheduled implementation
5. Verification after change
6. Documentation

> Never make unauthorized changes — always follow change management.

### Patch Management
- Identify → Evaluate → Test → Deploy → Verify → Document
- Critical patches: deploy within 24–72 hours
- Emergency patches may bypass normal change process

---

## 7.6 Business Continuity and Disaster Recovery

### BCP vs. DRP
| Aspect | BCP | DRP |
|---|---|---|
| Focus | Business processes | IT systems |
| Goal | Business continues (may be degraded) | IT systems restored |
| Trigger | Any disruptive event | Disaster declaration |
| Nature | Proactive | Reactive |

### Recovery Sites
| Site Type | Readiness | Cost | RTO |
|---|---|---|---|
| **Hot Site** | Fully operational; data synced | Highest | Hours |
| **Warm Site** | Equipment present; not fully configured | Medium | Days |
| **Cold Site** | Space available; equipment must be acquired | Lowest | Weeks |
| **Mobile Site** | Portable facility (trailer/truck) | Variable | Variable |
| **Reciprocal Agreement** | Mutual agreement with another org | Low | Unpredictable |
| **Cloud Site** | On-demand cloud recovery | Variable | Hours–Days |

### Backup Types
| Type | What's Backed Up | Restore Complexity | Speed |
|---|---|---|---|
| **Full** | Everything | Simple (1 set) | Slowest to back up |
| **Incremental** | Changes since last backup | Complex (need full + all incrementals) | Fastest backup |
| **Differential** | Changes since last full | Medium (full + last differential) | Medium |

### BCP/DRP Testing (Least → Most Disruptive)
1. **Checklist review** — Review plan on paper
2. **Tabletop exercise** — Walk through scenario in discussion
3. **Walk-through / Simulation** — Role-play the response
4. **Parallel test** — Run alternate site without disrupting production
5. **Full interruption** — Actually failover; shut down primary; most disruptive and realistic

---

## 7.7 Identity Management Operations

### Account Management
- Create accounts with least privilege
- Regular access reviews/recertification
- Immediately disable accounts on termination
- Monitor privileged accounts closely
- Audit dormant accounts

### Session Management
- Session timeouts for inactive sessions
- Screen locks (required after inactivity)
- Concurrent session limits

---

## 7.8 Malware and Threat Management

### Malware Types
| Type | Description |
|---|---|
| **Virus** | Attaches to files; requires user action to spread |
| **Worm** | Self-replicating; spreads over network without user action |
| **Trojan** | Appears legitimate; hidden malicious payload |
| **Ransomware** | Encrypts data; demands payment |
| **Rootkit** | Hides malware in kernel/OS level |
| **Spyware** | Gathers user data covertly |
| **Adware** | Displays unwanted ads; may be spyware |
| **Keylogger** | Records keystrokes |
| **Backdoor** | Unauthorized remote access capability |
| **Botnet** | Network of compromised systems |
| **RAT** | Remote Access Trojan — full remote control |

### Malware Detection Methods
- **Signature-based** — Matches known malware signatures; misses new malware
- **Heuristic/Behavioral** — Detects malware-like behavior; catches new variants
- **Sandbox** — Executes suspicious file in isolated environment

---

## 7.9 Resource Protection

### Data Destruction Methods
| Method | Description | Use Case |
|---|---|---|
| Overwriting | Write 0s/1s over data | Reuse in same security environment |
| Degaussing | Strong magnetic field; destroys magnetic media | HDDs, tapes |
| Cryptographic erase | Destroy encryption keys | SSDs, encrypted media |
| Physical destruction | Shred, melt, incinerate | Highest sensitivity |

### Object Reuse
- Must ensure no previous data remains before reuse
- Different controls based on media type and sensitivity

---

## 7.10 Investigations and Evidence

### Types of Evidence
| Type | Description |
|---|---|
| **Direct** | Directly proves a fact |
| **Circumstantial** | Implies but doesn't directly prove |
| **Corroborative** | Supports other evidence |
| **Hearsay** | Second-hand; generally not admissible |
| **Best evidence** | Original preferred over copy |

### Evidence Handling Rules
- **Admissibility**: Legally obtained; chain of custody maintained
- **Authenticity**: Proven to be what it claims to be
- **Completeness**: Full picture, not cherry-picked
- **Reliability**: Trustworthy and consistent

---

## Key Takeaways for Exam

- IR lifecycle: Preparation → Detection → Containment → Eradication → Recovery → Lessons
- Containment BEFORE eradication — stop the spread first
- Order of volatility: RAM before disk; registers/cache first
- Chain of custody = admissibility; breaks in chain can invalidate evidence
- Hot site = immediate failover; cold site = cheapest, slowest
- Full backup = most data recovered; incremental = fastest backup, complex restore
- Full interruption test = most realistic but most disruptive
- BCP = proactive/process-focused; DRP = reactive/IT-focused
- Modified logs = indicator of intrusion
- NTP required for log integrity — inconsistent timestamps are suspicious
