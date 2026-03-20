# Domain 8 — Software Development Security

**Exam Weight: 10%**

---

## 8.1 Software Development Lifecycle (SDLC)

### SDLC Phases
| Phase | Activities | Security Focus |
|---|---|---|
| **1. Requirements** | Define functional/security requirements | Security requirements gathering |
| **2. Design** | Architecture, data flows, threat modeling | Threat modeling, security architecture review |
| **3. Development/Coding** | Write code | Secure coding standards, code review |
| **4. Testing** | Validate code | SAST, DAST, pen testing |
| **5. Deployment** | Release to production | Configuration hardening, deployment review |
| **6. Operations/Maintenance** | Monitor, patch, update | Vulnerability management, patching |
| **7. Disposal** | Decommission | Secure data disposal |

> Security should be integrated from the beginning (requirements phase), NOT bolted on at the end.

### NIST SP 800-27 SDLC Phases
1. Initiation
2. Development/Acquisition
3. Implementation
4. Operation/Maintenance
5. Disposal

---

## 8.2 Software Development Models

### Waterfall
- Sequential; each phase completes before next starts
- Poor fit for changing requirements
- Security testing often happens too late (end of development)

### Agile
- Iterative sprints; continuous delivery
- Security must be integrated into each sprint (DevSecOps)
- Better for changing requirements

### Spiral
- Risk-driven; combines waterfall and prototyping
- Security analysis at each iteration
- Good for high-risk, complex projects

### RAD (Rapid Application Development)
- Fast development using prototypes and user feedback
- Less documentation; risk of missing security requirements

### DevOps and DevSecOps
- **DevOps** — Integration of development and operations; CI/CD pipelines
- **DevSecOps** — Security integrated into every phase of DevOps
  - Security as code; automated security testing in pipeline
  - Shift-left security: test earlier = cheaper to fix

---

## 8.3 Secure Coding Principles

### OWASP Top 10 (Most Critical Web App Security Risks)
1. **Broken Access Control** — Users can act outside intended permissions
2. **Cryptographic Failures** — Weak/missing encryption; data exposed
3. **Injection** — SQL, LDAP, command injection via untrusted input
4. **Insecure Design** — Missing security controls at design phase
5. **Security Misconfiguration** — Default passwords, unnecessary features enabled
6. **Vulnerable and Outdated Components** — Libraries with known CVEs
7. **Identification and Authentication Failures** — Weak auth, session management
8. **Software and Data Integrity Failures** — CI/CD pipeline tampering, deserialization
9. **Security Logging and Monitoring Failures** — Missing detection capability
10. **Server-Side Request Forgery (SSRF)** — Server makes requests on behalf of attacker

### Input Validation
- **Validate ALL input** — Never trust user-supplied data
- **Whitelist** preferred over blacklist (allow known good, reject rest)
- **Server-side validation** required (client-side is bypassable)
- Sanitize and parameterize inputs

### Common Vulnerabilities

#### Injection Attacks
- **SQL Injection** — Malicious SQL via input fields
  - Mitigation: Parameterized queries/prepared statements, stored procedures, input validation
- **Command Injection** — OS commands via application
  - Mitigation: Avoid system calls; validate/sanitize input
- **LDAP Injection** — Manipulate LDAP queries
- **XSS (Cross-Site Scripting)** — Inject malicious scripts into web pages
  - Stored XSS: Script saved in DB; Reflected XSS: Script in URL
  - Mitigation: Output encoding, Content Security Policy (CSP)

#### Buffer Overflow
- Writing data beyond allocated buffer
- Can overwrite adjacent memory; execute arbitrary code
- Mitigation: Input validation, bounds checking, use safe languages/libraries
- Stack overflow vs. heap overflow

#### Cross-Site Request Forgery (CSRF)
- Forces authenticated user to submit malicious request
- Mitigation: CSRF tokens, SameSite cookies, referrer validation

#### Race Condition / TOCTOU
- Timing gap between check and use
- Attacker modifies resource in between
- Mitigation: Atomic operations, locks, mutual exclusion

#### Directory Traversal
- Using `../` to access files outside web root
- Mitigation: Input validation, restrict file access, run with least privilege

---

## 8.4 Software Testing Methods

### Static vs. Dynamic Testing
| Method | When | What |
|---|---|---|
| **SAST** (Static) | Before execution | Source code, binaries — finds logic flaws |
| **DAST** (Dynamic) | During execution | Running app from outside — finds runtime issues |
| **IAST** (Interactive) | During execution | Combines both; agents inside running app |
| **RASP** (Runtime) | In production | Self-protection inside running app |

### Code Review Types
- **Peer review** — Developer review by colleague
- **Formal inspection** — Structured meeting with defined roles (Fagan inspection)
- **Automated analysis** — Tools (SonarQube, Checkmarx)

### Fuzz Testing
- Send unexpected, malformed, or random input to find crashes
- Types: Mutation-based, generation-based, coverage-guided
- Effective for finding memory corruption, input validation bugs

---

## 8.5 Database Security

### Database Controls
| Control | Purpose |
|---|---|
| Views | Restrict what data users can see |
| Stored procedures | Controlled data access; prevent SQL injection |
| Encryption | Protect data at rest and in transit |
| Access controls | Least privilege for DB accounts |
| Database auditing | Log all access and changes |

### Database Concepts
- **Aggregation** — Combining data elements to create more sensitive result
- **Inference** — Deducing sensitive info from non-sensitive data
- **Polyinstantiation** — Multiple records with same key at different classification levels (protects against inference)
- **Data normalization** — Reduces redundancy; improves integrity

---

## 8.6 Application Security Controls

### Web Application Firewall (WAF)
- Filters HTTP traffic; protects against OWASP Top 10
- Compensating control — doesn't fix underlying vulnerability
- Should be used alongside secure coding, not instead of it

### Content Security Policy (CSP)
- HTTP header that restricts what resources a browser can load
- Effective against XSS attacks

### HTTP Security Headers
| Header | Protection |
|---|---|
| Content-Security-Policy | XSS mitigation |
| X-Frame-Options | Clickjacking protection |
| Strict-Transport-Security (HSTS) | Forces HTTPS |
| X-Content-Type-Options | MIME sniffing prevention |

### API Security
- Authenticate all API calls (OAuth 2.0, API keys)
- Rate limiting to prevent abuse
- Input validation for all API parameters
- HTTPS only; no sensitive data in URLs
- Principle of least privilege for API access

---

## 8.7 Mobile and Embedded Security

### Mobile Application Security
- Use platform security features (Keychain, Keystore)
- Don't store sensitive data locally if avoidable
- Certificate pinning to prevent MITM
- Secure communication (TLS 1.2+)
- Code obfuscation (anti-reverse engineering)

### Embedded Systems / IoT Security
- Change default passwords immediately
- Update firmware regularly (many devices never patched)
- Network segmentation — isolate IoT from critical systems
- Disable unnecessary services and ports

---

## 8.8 Change and Configuration Management in Development

### Secure Development Environment
- Separate development, testing, and production environments
- No production data in development/test
- Access controls between environments

### Version Control
- All code in version control (Git)
- Signed commits for integrity
- Branch protection on production branches
- Code review before merging

### Continuous Integration / Continuous Deployment (CI/CD)
- Automated build, test, and deployment pipeline
- Security gates: automated SAST/DAST scans must pass before deploy
- Dependency scanning: check libraries for known CVEs
- Container scanning: Docker image vulnerabilities

---

## 8.9 Malicious Code in Development

### Backdoors
- Unauthorized access mechanism left by developer
- Difficult to detect through normal testing

### Logic Bombs
- Code that executes when specific condition is met
- Planted by malicious insider
- Detection: Code review, behavioral monitoring

### Easter Eggs
- Hidden functionality in software; unprofessional; policy violation

### Covert Channels in Code
- Communication paths not intended for data transfer
- Timing channels, storage channels

---

## 8.10 Applets and Mobile Code

### Java Applets
- Run in browser sandbox
- Limited access to host system (sandbox restrictions)
- Largely deprecated

### ActiveX Controls
- Microsoft technology; run in browser
- No sandbox — full access to Windows environment
- High security risk; avoid

### Script Safety
- JavaScript: can be malicious (XSS, drive-by download)
- Sandboxing browser limits impact
- NoScript/CSP can restrict script execution

---

## 8.11 2024 Exam Updates (Domain 8)

### Software Bill of Materials (SBOM)
- Complete inventory of all software components, libraries, dependencies in an application
- Critical for supply chain risk management
- Enables rapid impact assessment when a library CVE is disclosed (e.g., Log4Shell)
- Required by US Executive Order 14028 (2021) for federal software

### Supply Chain Security
- Open source libraries = major attack surface (typosquatting, dependency confusion, malicious maintainers)
- **SCA (Software Composition Analysis)** — automated tools to identify vulnerable third-party libraries
- Vet vendors and open source dependencies before use
- Code signing to verify artifact integrity

### SAFe (Scaled Agile Framework)
- Enterprise-scale agile methodology — added to 2024 exam outline
- Security must be integrated at scale across multiple agile teams

### OWASP Top 10 (2021 — Current)
1. Broken Access Control
2. Cryptographic Failures
3. Injection (SQL, command, LDAP)
4. Insecure Design
5. Security Misconfiguration
6. Vulnerable and Outdated Components
7. Identification and Authentication Failures
8. Software and Data Integrity Failures
9. Security Logging and Monitoring Failures
10. Server-Side Request Forgery (SSRF)

## Key Takeaways for Exam

- Security must be built in from requirements, not added at the end
- OWASP Top 10 — know the list; injection and broken access control are top risks
- Parameterized queries prevent SQL injection
- WAF is a compensating control, not a fix for insecure code
- SAST = static (source code); DAST = dynamic (running app)
- DevSecOps = security in every CI/CD pipeline stage
- Buffer overflow: write past allocated buffer → code execution
- CSRF: tricks authenticated user into submitting malicious request
- XSS: inject scripts into web page; mitigate with output encoding and CSP
- Logic bombs = conditional malicious code; backdoors = unauthorized access paths
