# Domain 3 — Security Architecture and Engineering

**Exam Weight: 13%**

---

## 3.1 Security Models

### Bell-LaPadula Model (Confidentiality)
- Designed for government/military classified environments
- **No Read Up** (Simple Security Property) — subject cannot read data at higher classification
- **No Write Down** (Star Property / *-property) — subject cannot write data to lower classification
- **Strong Star Property** — subjects can only read/write at their own level
- **Goal: Prevent information from flowing to unauthorized subjects**

### Biba Integrity Model (Integrity)
- Opposite of Bell-LaPadula — protects integrity, not confidentiality
- **No Read Down** — subjects cannot read data at lower integrity level (could corrupt)
- **No Write Up** — subjects cannot write to higher integrity level (prevents contamination)
- Used in: financial systems, safety-critical systems

### Clark-Wilson Integrity Model
- Protects integrity through well-formed transactions
- **CDI** — Constrained Data Items (protected data)
- **UDI** — Unconstrained Data Items (input from untrusted sources)
- **IVP** — Integrity Verification Procedures (checks CDI validity)
- **TP** — Transformation Procedures (only way to modify CDI)
- Enforces: separation of duties, auditing, well-formed transactions

### Brewer-Nash Model (Chinese Wall)
- Prevents conflict of interest
- A subject who accesses Company A's data cannot access competitor Company B's data
- Used in consulting/financial environments handling multiple clients

### Take-Grant Model
- Subjects can take or grant rights to other subjects
- Simple rights: Take, Grant, Create, Remove

### Graham-Denning Model
- 8 protection rights: create/delete objects and subjects, read/grant/delete/transfer access rights

### Lattice-Based Access Control
- Uses security labels (levels and compartments)
- Subject can access objects at or below their clearance level

---

## 3.2 Trusted Computing Base (TCB)

- **TCB** — Everything in the system that is responsible for enforcing security policy (hardware, software, firmware)
- **Reference Monitor** — Abstract concept; enforces access between subjects and objects; must be tamper-proof
- **Security Kernel** — Hardware/software implementation of the reference monitor
- Must be: Complete (enforces all accesses), Isolated (tamper-proof), Verifiable (auditable)

### Open vs. Closed Systems
| Type | Description |
|---|---|
| **Open System** | Built on publicly known standards; interoperable (e.g., Linux) |
| **Closed System** | Proprietary; vendor-dependent (e.g., some mainframes) |

### Security Perimeter
- Boundary separating the TCB from the rest of the system
- Everything inside the boundary is trusted

---

## 3.3 Security Evaluation Models

### TCSEC (Orange Book — US)
- Trusted Computer System Evaluation Criteria
- Military/government focus
- Levels: D (Minimal) → C1, C2 (Discretionary) → B1, B2, B3 (Mandatory) → A1 (Verified)
- Operational assurance requirements: System Architecture, System Integrity, Covert Channel Analysis, Trusted Facility Management, Trusted Recovery

### ITSEC (European)
- Information Technology Security Evaluation Criteria
- Evaluates **functionality** and **assurance** separately
- Functionality: F1–F10 | Assurance: E0–E6
- Not used in USA

### Common Criteria (CC)
- International standard (ISO 15408)
- Combines TCSEC and ITSEC concepts
- **PP** (Protection Profile) — security requirements for a category of products
- **ST** (Security Target) — security spec for a specific product
- **EAL** (Evaluation Assurance Level) — 1–7 (7 = highest)
- Recognized internationally

### Rainbow Series
| Book | Topic |
|---|---|
| Orange Book | TCSEC (main evaluation criteria) |
| Red Book | Trusted Network Interpretation |
| Green Book | Password Management |
| Tan Book | Audit |
| Aqua Book | Glossary |
| Brown Book | Trusted Facilities Management |

---

## 3.4 Cryptography

### Terminology
| Term | Definition |
|---|---|
| **Plaintext** | Readable data before encryption |
| **Ciphertext** | Encrypted data |
| **Encryption** | Converting plaintext to ciphertext |
| **Decryption** | Reverse of encryption |
| **Key** | Secret value used for encryption/decryption |
| **Algorithm (cipher)** | Mathematical function for encryption |
| **Cryptanalysis** | Breaking encryption |
| **Steganography** | Hiding data within another file (not encryption) |

### Symmetric Cryptography
- Same key used for encryption and decryption
- Fast; suitable for bulk data encryption
- Key distribution problem (how to share the key securely)
- Does NOT provide non-repudiation or authentication inherently
- Larger key size = more secure (prefer > 128 bits)

| Algorithm | Key Size | Notes |
|---|---|---|
| DES | 56-bit | Broken — don't use |
| 3DES | 112 or 168-bit | Deprecated; still tested |
| AES | 128/192/256-bit | Current standard (Rijndael algorithm) |
| Blowfish | 32–448-bit | Bruce Schneier; bcrypt on Linux |
| RC4 | Variable | Stream cipher; broken (WEP) |
| RC5 | 0–2048-bit | Variable block sizes |
| IDEA | 128-bit | Used in original PGP |

**AES Details**: Block cipher, 128-bit blocks, variable key (128/192/256), selected over Twofish, RC6, Serpent, MARS

### Asymmetric Cryptography
- Different keys: Public key (share freely) + Private key (keep secret)
- Slow; typically used for key exchange and digital signatures
- Provides: authentication, non-repudiation, confidentiality
- Key pairs: what one key encrypts, only the other can decrypt

| Algorithm | Use | Notes |
|---|---|---|
| RSA | Key exchange, signatures | Based on factoring large primes; 2048-bit minimum |
| Diffie-Hellman | Key exchange only | Not for encryption; discrete log problem |
| ECC (Elliptic Curve) | Key exchange, signatures | Smaller keys = equivalent security; mobile-friendly |
| El Gamal | Encryption, signatures | Based on discrete log |
| DSA | Digital signatures only | US gov standard |

### Hybrid Cryptography
- Uses asymmetric to exchange a symmetric session key
- Uses symmetric for actual data encryption
- Example: TLS (RSA/ECC for key exchange, AES for data)

### Hashing (Integrity)
- One-way function: plaintext → hash (cannot reverse)
- Same input always produces same output
- Any change to input produces completely different hash
- Used for: password storage, file integrity, digital signatures

| Algorithm | Output Size | Notes |
|---|---|---|
| MD5 | 128-bit | Broken for collision resistance; avoid for crypto |
| SHA-1 | 160-bit | Deprecated; broken |
| SHA-256 | 256-bit | Current standard (SHA-2 family) |
| SHA-3 | Variable | Completely different design than SHA-2 |
| RIPEMD | 128–320-bit | European alternative |
| HMAC | Hash-based MAC | Adds a key to hashing for authentication |

### Digital Signatures
1. Sender hashes the message
2. Sender encrypts the hash with their **private key**
3. Recipient decrypts with sender's **public key**
4. Recipient independently hashes the message and compares

Provides: **Authentication** (identity), **Integrity** (unchanged), **Non-repudiation** (can't deny)

### PKI (Public Key Infrastructure)
| Component | Role |
|---|---|
| CA (Certificate Authority) | Issues and signs digital certificates |
| RA (Registration Authority) | Verifies identity before CA issues cert |
| CRL (Certificate Revocation List) | List of revoked certificates |
| OCSP | Real-time certificate revocation status |
| Certificate | Contains public key + identity info, signed by CA |

**X.509** — Standard for digital certificate format

### Encryption Modes (Block Ciphers)
| Mode | Error Propagation | Notes |
|---|---|---|
| ECB (Electronic Codebook) | No propagation | Patterns visible — avoid |
| CBC (Cipher Block Chaining) | Propagates | Most common; each block XOR'd with previous |
| CFB (Cipher Feedback) | Propagates | Stream cipher from block cipher |
| OFB (Output Feedback) | No propagation | Stream cipher; errors don't propagate |
| CTR (Counter) | No propagation | Parallelizable; good for long messages |

### Link vs. End-to-End Encryption
| Type | What's Encrypted | Done By |
|---|---|---|
| **Link Encryption** | Everything (headers + payload) — "black pipe" | Service providers |
| **End-to-End** | Payload only; headers visible | Users/applications |
> You can layer both types

### Email Security
| Protocol | Purpose |
|---|---|
| S/MIME | Email signing and encryption (certificate-based) |
| PGP/GPG | Email encryption (web of trust model) |
| DKIM | Domain validation for email authentication |
| SPF | Sender Policy Framework — validates sending mail server |
| DMARC | Policy framework combining SPF + DKIM |

> FTP and Telnet are unencrypted — use SFTP/SSH instead

---

## 3.5 Physical Security

### Site Selection and Design
- **Crime Prevention Through Environmental Design (CPTED)** — design environment to reduce crime
- Layers: Perimeter → Exterior → Interior → Secure areas
- Lighting, fencing, landscaping, access control points

### Perimeter Controls
| Control | Type | Notes |
|---|---|---|
| Fences | Preventive/Deterrent | 8+ feet for high security |
| CCTV | Detective (NOT preventive) | Can also deter |
| Guards | Preventive/Deterrent | Most flexible control |
| Bollards | Preventive | Vehicle barriers |
| Mantraps | Preventive | Double-door airlock |

### Environmental Threats
- Natural: earthquakes, floods, tornadoes
- Supply system: power outages, water, gas
- Manmade: vandalism, fraud, theft
- **Life safety takes PRECEDENCE over all other concerns**

### Fire Suppression
| Fire Class | Fuel | Suppression |
|---|---|---|
| A | Common materials (wood, paper) | Water, soda acid |
| B | Liquids / gas | CO₂, soda acid (removes fuel) |
| C | Electrical | CO₂, gas (NEVER water!) |
| D | Metals | Dry powder only |

**Halon** (suppressant):
- 1211 = portable units
- 1301 = flooding systems
- **FM-200** = most common Halon replacement (others: CEA, NAF, FE-13, Argon/Inergen)

**Sprinkler Types**:
- **Wet pipe** — always contains water; activates immediately
- **Dry pipe** — water in tank; only fills pipes when triggered by heat
- **Pre-action** — MOST RECOMMENDED for data centers; two-stage: air pressure released when heat detected, then sprinklers trigger

**Temperature Thresholds**:
- Computer hardware: 175°F (80°C)
- Magnetic media: 100°F (37°C)
- Paper: 350°F (176°C)

### Power Protection
| Threat | Control |
|---|---|
| Power outage | UPS (short-term), generator (long-term) |
| Surge | Surge protectors |
| Sag/brownout | Voltage regulator |
| Noise | Line conditioner |
| EMI/EMP | Faraday cage |

### Emanation Security
- **TEMPEST** — US gov standard for protecting against EM emanation attacks
- **Faraday cage** — Shields against EM emissions
- **White noise** — Masks emanations

---

## 3.6 Virtualization and Cloud

### Virtualization Types
| Type | Description |
|---|---|
| Type 1 Hypervisor | Bare-metal; runs directly on hardware (VMware ESXi, Hyper-V) |
| Type 2 Hypervisor | Runs on OS (VirtualBox, VMware Workstation) |
| Container | OS-level virtualization; shares kernel (Docker) |

### Cloud Service Models
| Model | Provider Manages | Customer Manages |
|---|---|---|
| IaaS | Hardware, networking | OS, apps, data |
| PaaS | Platform, runtime | Apps, data |
| SaaS | Everything | Data only |

### Cloud Deployment Models
- **Public** — Shared infrastructure, provider-managed
- **Private** — Dedicated infrastructure, org-managed
- **Community** — Shared by specific group/industry
- **Hybrid** — Mix of public + private

---

## 3.7 Hardware Security

### Trusted Platform Module (TPM)
- Hardware chip on motherboard
- Stores and processes cryptographic keys
- Used for: BitLocker, secure boot, hardware-based disk encryption
- More secure than software-only encryption

### Hardware Security Module (HSM)
- Dedicated crypto hardware device
- Stores private keys in tamper-resistant hardware
- Used for PKI, payment processing, code signing

---

## 3.8 Side-Channel and Covert Channel Attacks

### Side-Channel Attack
- Exploits information gained from physical implementation (timing, power consumption, EM emissions)
- Examples: Timing attacks, power analysis, acoustic attacks

### Covert Channel
- Communication path not intended for communication
- **Storage channel** — writing/reading shared storage
- **Timing channel** — encoding info via timing patterns

### TOCTOU (Time of Check to Time of Use)
- Race condition attack
- Attacker modifies resource between the check and the use

---

## Key Takeaways for Exam

- Bell-LaPadula = confidentiality (no read up, no write down)
- Biba = integrity (no read down, no write up) — opposite of BLP
- AES = current symmetric standard; RSA = current asymmetric standard
- Digital signatures: private key signs, public key verifies
- Hybrid crypto: asymmetric for key exchange, symmetric for data
- SHA-256 current standard hash; MD5/SHA-1 are broken
- Pre-action sprinklers are MOST RECOMMENDED for data centers
- TPM = hardware chip; HSM = dedicated crypto device
- Common Criteria EAL1–7; higher = more assurance
- CCTV is DETECTIVE, not preventive
