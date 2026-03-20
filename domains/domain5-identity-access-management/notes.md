# Domain 5 — Identity and Access Management (IAM)

**Exam Weight: 13%**

---

## 5.1 IAAA Framework

| Step | Description | Examples |
|---|---|---|
| **Identification** | User claims identity (no verification yet) | Username, employee ID, badge |
| **Authentication** | Proof of claimed identity | Password, MFA, biometric |
| **Authorization** | What an authenticated user is permitted to do | ACL, permissions, roles |
| **Accountability** | Logging actions to individual identities | Audit logs, SIEM |

> Authentication without accountability doesn't satisfy security requirements.

---

## 5.2 Authentication Factors

| Factor | Type | Examples |
|---|---|---|
| **Something you know** | Knowledge | Password, PIN, passphrase, security question |
| **Something you have** | Possession | Smart card, hardware token, phone (OTP) |
| **Something you are** | Inherence (biometric) | Fingerprint, iris, retina, voice, gait |
| **Somewhere you are** | Location | GPS location, IP address |
| **Something you do** | Behavior | Typing rhythm, mouse movement |

### MFA (Multi-Factor Authentication)
- Requires 2+ **different** factor types
- 2FA using two passwords = NOT MFA (both "something you know")
- Stronger than any single-factor method

### Authentication Protocols
| Protocol | Description |
|---|---|
| **PAP** | Password sent in plaintext; avoid |
| **CHAP** | Challenge-response; periodic re-authentication |
| **Kerberos** | Ticket-based; centralized; mutual authentication |
| **RADIUS** | Centralized AAA; UDP; widely used |
| **TACACS+** | Cisco; TCP; encrypts full packet |
| **LDAP** | Directory service protocol; basis for AD |
| **OAuth 2.0** | Authorization framework (delegation) — not authentication |
| **OpenID Connect** | Authentication layer on top of OAuth 2.0 |
| **SAML** | XML-based; federated SSO for web |

---

## 5.3 Biometrics

### Biometric Performance Metrics
| Metric | Description | Goal |
|---|---|---|
| **FRR** (False Rejection Rate) | Legitimate user incorrectly denied | Low |
| **FAR** (False Acceptance Rate) | Unauthorized user incorrectly accepted | Low (most dangerous) |
| **CER/EER** (Crossover Error Rate) | Point where FRR = FAR | Lower = better system |

> FAR is more dangerous than FRR (security risk vs. inconvenience).

### Biometric Accuracy Types (Best → Weakest)
1. Retina scan (most accurate — blood vessel patterns)
2. Iris scan (very accurate — iris pattern)
3. Fingerprint (accurate; most widely used)
4. Hand geometry
5. Voice recognition (most easily spoofed)
6. Signature dynamics

### Biometric Attack Types
- **Replay attack** — Present captured biometric sample
- **Spoofing** — Fake fingerprint, photo for facial recognition
- **Template poisoning** — Corrupt biometric database

---

## 5.4 Access Control Models

### Discretionary Access Control (DAC)
- Owner of resource controls access
- Flexible; users can grant/revoke others' access
- Weak — relies on user judgment
- Example: Traditional Windows file permissions, Linux chmod/chown

### Mandatory Access Control (MAC)
- System enforces access based on security labels
- Owner cannot override the system's decision
- Used in: classified government environments
- Example: SELinux, TCSEC B-level systems

### Role-Based Access Control (RBAC)
- Access based on job role/function
- Users are assigned to roles; roles have permissions
- Supports: least privilege, separation of duties
- Most common in enterprise environments

### Attribute-Based Access Control (ABAC)
- Access based on multiple attributes (user, resource, environment, action)
- Very flexible; can express complex policies
- Example: "Allow access to salary data only if user is in HR AND during business hours"

### Rule-Based Access Control
- Access governed by rules (often confused with RBAC)
- Rules are set by admin; not role-based
- Example: Firewall ACLs — "deny all traffic from IP range X"

### Access Control Comparison
| Model | Control By | Flexibility | Security |
|---|---|---|---|
| DAC | Owner | High | Low |
| MAC | System/Labels | Low | High |
| RBAC | Role | Medium | Medium-High |
| ABAC | Attributes | Very High | Configurable |

---

## 5.5 Privilege Management

### Least Privilege
- Users have minimum permissions necessary for their job function
- Applied to: users, processes, services, applications
- Remove excess privileges regularly

### Need to Know
- Even within your clearance level, you only access what you need for your specific task
- Compartmentalization enforces this

### Separation of Duties
- No single person has complete control over a critical process
- Prevents fraud and insider attacks
- Example: One person initiates a transaction, another approves it

### Privileged Account Management
- Admin/root accounts have elevated risks
- Use **Privileged Access Workstations (PAW)** for admin tasks
- Monitor privileged account activity closely
- Just-In-Time (JIT) access — grant elevated access only when needed

---

## 5.6 Federated Identity and SSO

### Single Sign-On (SSO)
- One authentication event grants access to multiple systems
- Reduces password fatigue; simplifies user experience
- Risk: Compromise of SSO = access to everything

### Federation
- Extends SSO across organizations/domains
- Identity provider (IdP) and service provider (SP) establish trust relationship
- User authenticates to IdP; IdP provides assertions to SPs

### Key Federation Technologies
| Technology | Protocol | Use Case |
|---|---|---|
| **SAML** | XML | Web-based SSO; enterprise federation |
| **OAuth 2.0** | JSON/HTTP | Authorization delegation (not authentication) |
| **OpenID Connect** | JSON/HTTP | Authentication on top of OAuth 2.0 |
| **WS-Federation** | SOAP/XML | Microsoft ecosystem |
| **Kerberos** | Proprietary | Internal network SSO (Active Directory) |

> OAuth = "I allow app X to access my Google Drive" (authorization, not who you are)
> OpenID Connect = "Sign in with Google" (authentication)
> SAML = "Log in to corporate portal, get access to all SaaS apps"

### Trust Relationships
- **Transitive trust** — If A trusts B and B trusts C, then A trusts C
- **Nontransitive trust** — Trust is limited to specific domains; doesn't propagate
- **One-way trust** — Domain A trusts Domain B, but not reverse
- **Two-way trust** — Mutual trust between domains

---

## 5.7 Identity Provisioning Lifecycle

### Provisioning
1. **Identity Proofing** — Verify who the person is before creating account
2. **Account Creation** — Create credentials, assign to roles
3. **Access Provisioning** — Grant permissions based on role

### Ongoing Management
- **Access review / Recertification** — Regular audit of who has what access
- **Privilege escalation monitoring** — Watch for unauthorized elevation
- **Dormant account management** — Disable/remove unused accounts

### Deprovisioning
- Immediately revoke access upon termination
- Disable (not delete) account initially to preserve audit trail
- Return all equipment and credentials

---

## 5.8 Directory Services

### LDAP (Lightweight Directory Access Protocol)
- Protocol for accessing directory services (port 389, LDAPS = 636)
- Structure: Distinguished Names (DNs) in hierarchical tree (DIT)
- Used by Active Directory, OpenLDAP

### Active Directory (AD)
- Microsoft's LDAP + Kerberos-based directory service
- **Domain** — Administrative boundary
- **Forest** — Collection of domains sharing schema
- **OU** (Organizational Unit) — Container for grouping objects
- **Group Policy** (GPO) — Apply settings to users/computers

### RADIUS vs. TACACS+
| Feature | RADIUS | TACACS+ |
|---|---|---|
| Transport | UDP | TCP |
| Encryption | Password only | Full packet |
| AAA | Combined | Separated |
| Vendor | Open standard | Cisco proprietary |
| Use | Wi-Fi 802.1X, ISP | Network device admin |

---

## 5.9 Zero Trust Architecture

- "Never trust, always verify" — no implicit trust even inside the network
- Every access request must be authenticated and authorized
- Principles:
  1. Verify explicitly (always authenticate, authorize using all data points)
  2. Use least privilege access (JIT, JEA — Just Enough Access)
  3. Assume breach (minimize blast radius; segment access)
- Components: Identity provider, device trust, micro-segmentation, policy engine

---

## 5.10 Physical and Logical Access

### Physical Access Controls
- **Something you have**: access badges, smart cards, keys
- **Something you know**: PIN for keypad entry
- **Something you are**: biometric readers at secure doors
- **Mantrap**: double-door airlock preventing tailgating

### Logical Access Controls
- **ACL** — List of subjects and their permitted actions on an object
- **Capabilities list** — Per-subject list of objects and rights (opposite of ACL)
- **Content-dependent access** — Access determined by data content (e.g., salary > $X)
- **Context-dependent access** — Access determined by environment (e.g., time, location)

---

## Key Takeaways for Exam

- IAAA order matters: identify → authenticate → authorize → account
- FAR is more dangerous than FRR (false acceptance = intruder gets in)
- CER/EER: where FRR and FAR cross — lower is better
- MAC = system enforces; DAC = owner controls; RBAC = role-based
- SAML = enterprise federated SSO; OAuth = authorization delegation; OIDC = authentication
- Kerberos uses tickets (not passwords) over the network
- SSO risk: single compromise = access to all systems
- Deprovisioning must happen immediately on termination
- Least privilege + need to know are applied together
- Zero Trust: never trust, always verify — even internal traffic
