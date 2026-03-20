# CISSP Mnemonics & Memory Aids

---

## OSI Model Layers (Domain 4)

**All People Seem To Need Data Processing**

| Layer | # | Mnemonic Word | Protocols |
|---|---|---|---|
| Application | 7 | **A**ll | HTTP, FTP, SMTP, DNS, SNMP |
| Presentation | 6 | **P**eople | SSL/TLS, JPEG, MPEG |
| Session | 5 | **S**eem | NetBIOS, RPC, SQL |
| Transport | 4 | **T**o | TCP, UDP |
| Network | 3 | **N**eed | IP, ICMP, IGMP, IPSec |
| Data Link | 2 | **D**ata | Ethernet, MAC, PPP, Frame Relay |
| Physical | 1 | **P**rocessing | Cables, hubs, repeaters |

---

## CIA Triad + Opposites (Domain 1)

| CIA | DAD (negative) |
|---|---|
| **C**onfidentiality | **D**isclosure |
| **I**ntegrity | **A**lteration |
| **A**vailability | **D**estruction |

---

## IAAA (Domain 5)

**I**dentification → **A**uthentication → **A**uthorization → **A**ccountability

- **I** = Who are you? (username)
- **A** = Prove it (password, MFA)
- **A** = What can you do? (permissions)
- **A** = What did you do? (audit logs)

---

## Risk Response Options (Domain 1)

**MATA** (or **TAME**)

| Letter | Strategy | Description |
|---|---|---|
| **M**itigate | Reduce | Implement controls to reduce likelihood/impact |
| **A**ccept | Accept | Live with the residual risk |
| **T**ransfer | Transfer | Insurance, contracts, outsourcing |
| **A**void | Avoid | Stop the activity entirely |

---

## Control Categories (Domain 1)

**Directive → Deterrent → Preventive → Compensating → Detective → Corrective → Recovery**

**"Did Dumb People Create Dreadful Computer Results?"**

| Type | Purpose |
|---|---|
| Directive | Set rules of behavior |
| Deterrent | Discourage bad behavior |
| Preventive | Stop incidents from occurring |
| Compensating | Substitute for failed primary control |
| Detective | Identify incidents |
| Corrective | Restore after incident |
| Recovery | Return to normal operations |

---

## Control Types (Domain 1)

**A.T.P.** — Administrative, Technical, Physical

| Type | Examples |
|---|---|
| Administrative (Managerial) | Policies, hiring, training, background checks |
| Technical (Logical) | Firewalls, IDS, encryption, access controls |
| Physical | Fences, locks, guards, CCTV |

---

## Fire Classes (Domain 3)

**A**sh, **B**ubbling, **C**rackles, **D**ust

| Class | Material | Suppression |
|---|---|---|
| A | Common (paper, wood) | Water, soda acid |
| B | Liquids/Gas | CO₂, soda acid (removes fuel) |
| C | Electrical | CO₂, gas (never water!) |
| D | Metals | Dry powder only |

**Memory**: **ABC** = Water works for A, not B and C

---

## ISC2 Code of Ethics Canons (Domain 1)

**"Protect Society, Act Honorably, Provide Competent Service, Advance the Profession"**

Priority order matters on the exam:
1. **Protect society**, the commonwealth, and the infrastructure
2. **Act honorably**, honestly, justly, responsibly, and legally
3. **Provide diligent** and competent service to principals
4. **Advance and protect** the profession

---

## Cryptography (Domain 3)

### Symmetric vs Asymmetric
- **Symmetric** = Same key (fast, bulk encryption) → "Same = Symmetric"
- **Asymmetric** = Different keys (slow, key exchange) → "Asymmetric = Apart"

### Hash Output Sizes
| Hash | Output |
|---|---|
| MD5 | 128-bit |
| SHA-1 | 160-bit |
| SHA-256 | 256-bit |
| SHA-3 | Variable |

**MD5 → 128, SHA-1 → 160** (just remember the jump)

---

## Security Models (Domain 3)

| Model | Focus | Rule |
|---|---|---|
| **Bell-LaPadula** | Confidentiality | No Read Up, No Write Down ("ss property") |
| **Biba** | Integrity | No Read Down, No Write Up |
| **Clark-Wilson** | Integrity | Well-formed transactions, separation of duties |
| **Brewer-Nash** | Confidentiality | Chinese Wall — no conflict of interest |
| **Take-Grant** | Access | Subjects take or grant rights to other subjects |

**Memory for Bell-LaPadula vs Biba**: Bell protects **secrets** (CIA), Biba protects **accuracy** (integrity — think "I" in CIA flipped)

---

## Rainbow Series (Domain 3)

| Color | Topic |
|---|---|
| **Orange Book** | TCSEC (US evaluation) |
| **Red Book** | Trusted network interpretation |
| **Green Book** | Password management |
| **Tan Book** | Audit |

---

## Network Attacks (Domain 4)

**DROWN DROWN**:
- **D**oS/DDoS
- **R**eplay attacks
- **O**n-path (MITM)
- **W**ar driving
- **N**etwork sniffing
- **D**NS poisoning
- **R**oute manipulation
- **O**verflow (buffer)
- **W**ireless eavesdropping
- **N**etwork scanning

---

## BCP/DRP Priority Order (Domain 7)

1. **Life safety** — Always first
2. **Environmental stability** (fire, utilities)
3. **Asset preservation** — Hardware, data
4. **Business continuity** — Get back to work

**"Life > Environment > Assets > Business"**

---

## Incident Response Steps (Domain 7)

**P-D-C-E-R-L**

1. **P**reparation
2. **D**etection & Identification
3. **C**ontainment
4. **E**radication
5. **R**ecovery
6. **L**essons Learned (Post-incident review)

---

## Data Classification (Domain 2)

### Government
**Top Secret → Secret → Confidential → Unclassified**

### Commercial
**Confidential → Private → Sensitive → Public**

**Memory**: Gov goes down from Top Secret; commercial goes down from Confidential.

---

## Penetration Testing Types (Domain 6)

| Type | Knowledge Level |
|---|---|
| **Black Box** | Zero knowledge (attacker's view) |
| **Gray Box** | Partial knowledge (insider threat simulation) |
| **White Box** | Full knowledge (developer/code access) |

Teams: **Red** = attackers, **Blue** = defenders, **Purple** = collaboration

---

## SDLC Phases (Domain 8)

**"I'm Delivering Incredible Testing Operations"**

1. **I**nitiation / Requirements
2. **D**evelopment / Acquisition
3. **I**mplementation
4. **T**esting / Assessment
5. **O**peration / Maintenance
6. **D**isposal

---

## OSI Model (Layer 1 → 7 alternate)

**"Please Do Not Throw Sausage Pizza Away"**
Physical, Data Link, Network, Transport, Session, Presentation, Application

## Symmetric Algorithms

**"23BRAIDS"** — 2fish, 3DES, Blowfish, RC5, AES, IDEA, DES, Skipjack

## Asymmetric Algorithms

**"DEREK"** — Diffie-Hellman, ElGamal, RSA, ECC, Knapsack

## Hash Functions

**"Has SHA or MD in the name"** — SHA-1, SHA-2, SHA-3, MD4, MD5

## ALE Formula

**"ALE = ARO × SLE"** — Ale (beer) makes you ARoSLE

## Evidence Admissibility

**"ARRB"** — Authentic, Relevant, Reliable, Believable (also: complete)

## BCP Testing Mnemonic

**"Can Students Take Pretty Finals"** — Checklist, Structured walkthrough, Tabletop, Parallel, Full interruption

## OWASP Top 10 (2021)

1. **B**roken Access Control
2. **C**ryptographic Failures
3. **I**njection
4. **I**nsecure Design
5. **S**ecurity Misconfiguration
6. **V**ulnerable Components
7. **A**uth Failures (Identification/Authentication)
8. **S**oftware/Data Integrity Failures
9. **L**ogging/Monitoring Failures
10. **S**SRF (Server-Side Request Forgery)

**"BCI IS VASLS"** — or just know the first 3 (Broken Access Control, Cryptographic Failures, Injection) appear most on the exam

## Key Numbers to Remember

| Fact | Value |
|---|---|
| DES key length | 56-bit effective (64 total, 8 parity) |
| 3DES with 3 keys | 168-bit effective |
| AES key sizes | 128, 192, 256-bit |
| RSA minimum | 2048-bit |
| MD5 output | 128-bit |
| SHA-1 output | 160-bit |
| Copyright duration | Life + 70 years |
| Patent duration | 20 years |
| Trademark | 10 years (renewable) |
| CISSP passing score | 700/1000 |
| CISSP questions | 100–150 (min 100, max 150; 25 unscored) |
| CISSP time | 3 hours |
| CPEs required | 120 per 3 years (min 40/year) |
| AMF | ~$125/year |
| Experience required | 5 years in 2+ domains |
| Associate period | 6 years to earn experience after passing |
