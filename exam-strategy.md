# CISSP Exam Strategy

---

## The #1 Rule: Think Like a Manager

The CISSP is a managerial exam, not a technical one. Every question should be answered from the perspective of a **senior security manager making risk-based business decisions** — not a technician implementing a solution.

> **Ask yourself**: "What would a CISO do?" not "What would a sysadmin do?"

---

## The "Best Answer" Framework

CISSP questions rarely have wrong answers — they have **better** and **best** answers. Use this hierarchy when stuck:

### Priority Order on Any Question

1. **Life safety** — Always the top priority. Nothing trumps human life.
2. **Follow policy** — If policy says X, do X. Don't improvise.
3. **Identify before acting** — Before responding, identify the scope of the problem.
4. **Containment before eradication** — Stop the bleeding before cleaning the wound.
5. **Risk-based decision** — Choose the option that best manages risk to an acceptable level.

### When Choosing Between Controls

- **Administrative > Technical > Physical** (prefer policy and training over technology)
- **Preventive > Detective > Corrective** (prefer to stop incidents from happening)
- **Least privilege always** — default to minimum necessary access

---

## Common Trap Patterns

### "Which should you do FIRST?"
Almost always: **Identify/Assess before act**. Before implementing a control, you need to understand the risk. Before responding to an incident, you identify what happened.

### "What is the PRIMARY goal?"
Risk management answers are usually: **reduce risk to an acceptable level** (not eliminate it — you can't eliminate all risk).

### "Who is RESPONSIBLE?"
- **Senior management** (CEO/executive) owns the risk and ultimately bears responsibility
- **CISO/CSO** is accountable for implementing security
- **Data owner** classifies data and determines access
- **Data custodian** maintains and protects the data
- **User** follows policy

### "Which FIRST when incident occurs?"
1. Contain → 2. Eradicate → 3. Recover → 4. Lessons learned

### "Policy vs. Technical Control?"
When both are options, **policy/administrative controls are typically first** because they establish the framework that technical controls support.

---

## CAT (Computerized Adaptive Testing) Strategy

- Questions **adapt to your ability** — a harder question means you got the last one right
- You **cannot go back** — answer carefully the first time
- Don't panic if questions seem hard — that's a good sign
- The exam ends at **100 questions** if the algorithm is confident you are above or below the 700/1000 threshold, or continues up to **150** if you're borderline
- Finishing early (at 100) is **not a bad sign** — it means the system reached high confidence in your result
- 25 of the questions are **unscored pretest items** — you won't know which; treat every question as scored

---

## Time Management

- **3 hours for 100–150 questions** ≈ ~1.5–2 minutes per question
- Don't rush early questions — they set your trajectory in CAT
- Flag difficult questions mentally but don't dwell — eliminate and choose, then move on
- Budget ~30 minutes for review if time allows

---

## Elimination Strategy

1. **Eliminate obviously wrong answers** first (usually 1-2 per question)
2. **Look for absolute language** ("always", "never", "only") — often wrong
3. **Look for the most complete answer** — CISSP favors comprehensive over narrow
4. **If two answers seem correct**: choose the one that addresses the root cause, not the symptom
5. **When stuck between two**: choose the **risk management / policy / process** option over the **technical / tool-specific** option

---

## Domain-Specific Tips

### Domain 1 — Security and Risk Management
- ALE = SLE × ARO — know how to calculate and interpret
- "Safeguard is worth implementing if ALE(before) − ALE(after) > Annual Cost of Safeguard"
- Management always owns risk; security team manages/implements
- Ethics: canon order matters — society first, not the client

### Domain 2 — Asset Security
- Classification is done by the **data owner**, not IT
- Data at rest, in transit, in use — different controls apply to each
- Retention policies are set by legal/compliance requirements, not IT preference

### Domain 3 — Security Architecture
- Bell-LaPadula = confidentiality (government/military)
- Biba = integrity (financial, medical records)
- "Trusted" ≠ "Secure" — a system can be trusted to behave a certain way even if that behavior is insecure
- Crypto: Asymmetric for key exchange, symmetric for bulk data

### Domain 4 — Network Security
- OSI Layer 2 = MAC, switches | Layer 3 = IP, routers
- Firewalls are NOT intrusion detection — IDS detects, IPS prevents
- VPN options: IPSec (network layer), SSL/TLS (transport/app layer)
- Wireless: WPA3 is current, WEP is broken, WPA2 still widely tested

### Domain 5 — IAM
- MFA: something you know + something you have + something you are
- Kerberos: uses tickets, not passwords over network
- OAuth = authorization, not authentication
- SAML = federated authentication for web SSO
- Zero Trust: "never trust, always verify" — even internal traffic

### Domain 6 — Assessment and Testing
- Pen test ALWAYS requires written authorization first
- Vulnerability scan = identify weaknesses; Pen test = actually exploit them
- Risk assessment precedes security assessment
- SOC 1 = financial controls; SOC 2 = security/availability; SOC 3 = public report

### Domain 7 — Security Operations
- Chain of custody — critical for forensic evidence admissibility
- Order of volatility: registers/cache → RAM → swap → disk → remote logs → archives
- Change management must be followed — never make unauthorized changes
- Need to know + least privilege = always apply together

### Domain 8 — Software Development Security
- Security must be built in from requirements, not bolted on at the end
- OWASP Top 10 — know the list and mitigations
- Code review > dynamic testing for finding logic flaws
- WAF (Web Application Firewall) is a compensating control, not a fix

---

## Day-Before Checklist

- [ ] Review `mnemonics.md` — key memory aids
- [ ] Review `formulas-reference.md` — especially SLE/ALE/ARO
- [ ] Review `exam-strategy.md` (this file)
- [ ] Get 8 hours of sleep
- [ ] No cramming — trust your preparation
- [ ] Bring valid photo ID
- [ ] Arrive 15–30 minutes early

---

## After the Exam

- If you see "Congratulations" — you passed
- Results are immediate at the testing center
- If you failed, ISC2 provides a diagnostic report by domain
- **Retake wait**: 2nd attempt: 30 days | 3rd: 90 days | 4th+: 180 days | Max 3 per year

---

## ISC2 Answer Philosophy (Research-Confirmed Patterns)

| If the question asks about... | Answer direction |
|---|---|
| What to do FIRST when you discover a problem | Identify scope / conduct risk assessment |
| Technical vs. administrative control | Administrative/policy usually wins |
| Vendor/employee conflict of interest | Disclosure, recuse, or separation of duties |
| Risk that can't be fully mitigated | Accept, document, and monitor |
| Security vs. usability | Security — least disruptive path |
| Investigation starting point | Preserve evidence first; don't alert suspect |
| Business continuity decision | BIA results drive the decision |
| Security vs. compliance | Security (compliance is a floor, not a ceiling) |
| Laws of different countries conflict | Apply the more restrictive law |

**Never** select answers that involve ignoring, hiding, or delaying security issues.
