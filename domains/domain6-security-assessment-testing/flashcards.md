# Domain 6 — Security Assessment and Testing Flashcards

---

**Q:** What is the difference between a vulnerability assessment and a penetration test?
**A:** Vulnerability assessment FINDS weaknesses; penetration test actually EXPLOITS them to prove impact

---

**Q:** What must ALWAYS happen before a penetration test?
**A:** Written authorization from the appropriate authority — always required

---

**Q:** What are the 4 phases of penetration testing?
**A:** Planning → Discovery (Reconnaissance) → Attack (Exploitation) → Reporting

---

**Q:** What is a Black Box penetration test?
**A:** Tester has NO prior knowledge; simulates an external attacker

---

**Q:** What is a White Box penetration test?
**A:** Tester has FULL knowledge (architecture, code, credentials); simulates insider/developer

---

**Q:** What is a Gray Box penetration test?
**A:** Tester has PARTIAL knowledge; simulates insider threat or compromised user

---

**Q:** What is a Red Team?
**A:** External attackers; simulate real adversary; stealthy; most expensive

---

**Q:** What is a Blue Team?
**A:** Defenders; have knowledge of the organization; run frequently; least expensive

---

**Q:** What is a Purple Team?
**A:** Collaboration between Red and Blue to improve overall security posture

---

**Q:** What is SOC 1?
**A:** Report on controls relevant to financial reporting; audience = financial auditors

---

**Q:** What is SOC 2?
**A:** Report on security, availability, processing integrity, confidentiality, and privacy controls

---

**Q:** What is the difference between SOC 2 Type I and Type II?
**A:** Type I = point-in-time snapshot (controls exist); Type II = over a period (controls are effective)

---

**Q:** What is CVSS?
**A:** Common Vulnerability Scoring System — 0 to 10 scale for vulnerability severity

---

**Q:** What CVSS score is considered Critical?
**A:** 9.0 – 10.0

---

**Q:** What is a CVE?
**A:** Common Vulnerabilities and Exposures — standardized unique identifier for known vulnerabilities

---

**Q:** What is SAST?
**A:** Static Application Security Testing — analyzes source code WITHOUT executing it; finds logic flaws

---

**Q:** What is DAST?
**A:** Dynamic Application Security Testing — tests RUNNING application from outside; black-box testing

---

**Q:** What is fuzzing?
**A:** Sending random, unexpected, or malformed input to find crashes and vulnerabilities

---

**Q:** What is signature-based IDS detection?
**A:** Compares traffic against database of known attack signatures; misses novel/zero-day attacks

---

**Q:** What is anomaly-based IDS detection?
**A:** Establishes normal baseline; alerts on deviations; detects new attacks; higher false positive rate

---

**Q:** What is the difference between IDS and IPS?
**A:** IDS = passive (monitors and alerts only); IPS = inline (actively blocks threats)

---

**Q:** What is the main risk of IPS over IDS?
**A:** False positives can block legitimate traffic; IDS false positives are just noisy alerts

---

**Q:** What is a True Positive in IDS terms?
**A:** Correctly detected actual attack (alert is accurate)

---

**Q:** What is a False Negative in IDS terms?
**A:** Attack occurred but was NOT detected (most dangerous — missed attack)

---

**Q:** What NIST publication covers continuous monitoring?
**A:** NIST SP 800-137

---

**Q:** What is war driving?
**A:** Driving around with a device to discover and map wireless access points

---

**Q:** What is passive reconnaissance?
**A:** Gathering info without touching the target (OSINT, WHOIS, DNS lookups, social media)

---

**Q:** What is active reconnaissance?
**A:** Directly interacting with the target (port scanning, ping sweeps, banner grabbing)

---

**Q:** What does a vulnerability scanner do?
**A:** Identifies and catalogs known vulnerabilities in systems; does NOT exploit them

---

**Q:** What is regression testing?
**A:** Verifying that a fix or change didn't break other functionality

---

**Q:** What is user acceptance testing (UAT)?
**A:** Testing by end users to verify the system meets their requirements before release
