# Domain 5 — Identity and Access Management Flashcards

---

**Q:** What are the four IAAA components in order?
**A:** Identification → Authentication → Authorization → Accountability

---

**Q:** What is Identification?
**A:** Claiming an identity (username, employee ID) — no verification yet

---

**Q:** What are the three traditional authentication factors?
**A:** Something you know (password), Something you have (token), Something you are (biometric)

---

**Q:** What makes MFA different from two passwords?
**A:** MFA requires two DIFFERENT factor types; two passwords are both "something you know" — NOT MFA

---

**Q:** What is FAR and why is it more dangerous than FRR?
**A:** False Acceptance Rate = unauthorized user accepted; more dangerous because it's a security breach. FRR = legitimate user rejected (inconvenience only)

---

**Q:** What is the CER (Crossover Error Rate)?
**A:** The point where FAR equals FRR; lower CER = better biometric system

---

**Q:** What is the most accurate biometric?
**A:** Retina scan (blood vessel patterns at back of eye)

---

**Q:** What is the most commonly used biometric?
**A:** Fingerprint

---

**Q:** What is the most easily spoofed biometric?
**A:** Voice recognition

---

**Q:** What is DAC (Discretionary Access Control)?
**A:** Resource owner controls access; flexible but weaker; users can grant/revoke others' access

---

**Q:** What is MAC (Mandatory Access Control)?
**A:** System enforces access based on security labels; owner cannot override; used in classified environments

---

**Q:** What is RBAC (Role-Based Access Control)?
**A:** Access based on job role; users assigned to roles; roles have permissions; most common in enterprise

---

**Q:** What is ABAC (Attribute-Based Access Control)?
**A:** Access based on multiple attributes (user, resource, environment, time); most flexible model

---

**Q:** Which access control model does the government typically use for classified data?
**A:** MAC (Mandatory Access Control)

---

**Q:** What is Least Privilege?
**A:** Users have the minimum permissions necessary for their job function — no more

---

**Q:** What is Need to Know?
**A:** Even within your clearance level, you only access what you need for your specific current task

---

**Q:** What is Separation of Duties?
**A:** Critical tasks split among multiple people so no single person has complete control; prevents fraud

---

**Q:** What is Kerberos?
**A:** Ticket-based authentication protocol; centralized Key Distribution Center (KDC); mutual authentication; doesn't send passwords over network

---

**Q:** What is the difference between OAuth 2.0 and OpenID Connect?
**A:** OAuth 2.0 = authorization (delegation); OpenID Connect = authentication layer on top of OAuth

---

**Q:** What is SAML used for?
**A:** Security Assertion Markup Language — federated SSO for web applications; XML-based; enterprise federation

---

**Q:** What is the risk of SSO?
**A:** Single compromise = access to ALL connected systems

---

**Q:** What is identity federation?
**A:** Extending SSO across organizations; IdP authenticates users who then access multiple SPs

---

**Q:** What is transitive trust?
**A:** If A trusts B and B trusts C, then A trusts C

---

**Q:** What is a nontransitive trust?
**A:** Trust limited to specific domains; does NOT propagate to other domains

---

**Q:** What must happen to accounts immediately when an employee is terminated?
**A:** Immediately disable (not delete) the account; revoke access; preserve audit trail

---

**Q:** What is identity proofing?
**A:** Verifying who a person really is before creating their account/credentials

---

**Q:** What is Just-In-Time (JIT) access?
**A:** Grant elevated/privileged access only when needed; revoke immediately after

---

**Q:** What is a Mantrap?
**A:** Double-door airlock entry system that prevents tailgating; only one door open at a time

---

**Q:** What does LDAP stand for and what port does it use?
**A:** Lightweight Directory Access Protocol; port 389 (LDAPS = 636 with TLS)

---

**Q:** What is the difference between RADIUS and TACACS+?
**A:** RADIUS = UDP, encrypts password only; TACACS+ = TCP, encrypts entire packet, Cisco proprietary

---

**Q:** What is a Capability List?
**A:** Per-subject list of objects and access rights (opposite of ACL which is per-object)

---

**Q:** What is context-dependent access control?
**A:** Access decision based on environmental context (time of day, location, device)
