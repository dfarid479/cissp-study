# Domain 7 — Security Operations Flashcards

---

**Q:** What are the 6 phases of the NIST Incident Response lifecycle?
**A:** Preparation → Detection & Analysis → Containment → Eradication → Recovery → Post-Incident (Lessons Learned)

---

**Q:** During incident response, what comes before eradication?
**A:** Containment — stop the spread before cleaning up

---

**Q:** What is Chain of Custody?
**A:** Documentation tracking evidence from collection through court; must be unbroken for evidence to be admissible

---

**Q:** What is the Order of Volatility? (first to last)
**A:** CPU registers/cache → RAM → Swap/page file → Network connections → Running processes → Disk → Remote logs → Backups

---

**Q:** Why must volatile data be collected first in forensics?
**A:** It disappears when power is lost (RAM, registers, network connections)

---

**Q:** What is a forensic image?
**A:** A bit-for-bit (exact sector-level) copy of storage media; work is done on the copy, never the original

---

**Q:** How do you verify a forensic image's integrity?
**A:** Hash the image (MD5 or SHA-256) and compare with hash of original

---

**Q:** What is a write blocker?
**A:** Hardware or software device that prevents any writes to evidence media during acquisition

---

**Q:** What is the purpose of mandatory vacations in security operations?
**A:** Force time away to allow detection of ongoing fraud (minimum 1 week)

---

**Q:** What does SIEM stand for and what does it do?
**A:** Security Information and Event Management — aggregates and correlates logs from multiple sources for centralized alerting

---

**Q:** What is NetFlow?
**A:** Cisco feature that collects IP traffic statistics (source, destination, bytes, ports) at network interfaces

---

**Q:** Why are consistent timestamps critical in log management?
**A:** Required for accurate log correlation; inconsistent timestamps often indicate tampered logs or misconfigured clocks

---

**Q:** What should you do if you discover modified log files?
**A:** Treat it as a sign of intrusion or malicious activity — investigate immediately

---

**Q:** What is the difference between BCP and DRP?
**A:** BCP = proactive; focuses on business processes continuing; DRP = reactive; focuses on restoring IT systems

---

**Q:** What is a Hot Site?
**A:** Fully operational alternate site with synced data; fastest recovery (hours); most expensive

---

**Q:** What is a Cold Site?
**A:** Physical space available but no equipment; requires procurement and setup; cheapest; slowest (weeks)

---

**Q:** What is a Warm Site?
**A:** Equipment present but not fully configured; medium cost and recovery time (days)

---

**Q:** Which backup type is fastest to perform but slowest to restore?
**A:** Incremental backup (only changes since last backup; restore requires full + ALL incrementals)

---

**Q:** Which backup type is slowest to perform but fastest to restore?
**A:** Full backup (restores from single set)

---

**Q:** What is a differential backup?
**A:** Backs up all changes since last FULL backup; restore needs only the full + the latest differential

---

**Q:** List BCP/DRP tests from least to most disruptive.
**A:** Checklist review → Tabletop exercise → Walk-through/Simulation → Parallel test → Full interruption

---

**Q:** What is a Full Interruption test?
**A:** Actually fail over to alternate site and shut down primary operations; most realistic and most disruptive

---

**Q:** What is a Parallel test?
**A:** Run alternate site without shutting down primary; validates recovery without disruption

---

**Q:** What is the Order of Volatility used for?
**A:** Determining the sequence for collecting digital evidence in forensic investigations

---

**Q:** What malware type replicates itself across networks without user action?
**A:** Worm

---

**Q:** What malware type attaches to files and requires user action to spread?
**A:** Virus

---

**Q:** What malware type hides at the kernel/OS level?
**A:** Rootkit

---

**Q:** What does degaussing do?
**A:** Uses a strong magnetic field to destroy data on magnetic media (HDDs, tapes)

---

**Q:** What is the most secure method of data destruction for highly sensitive media?
**A:** Physical destruction (shredding, melting, incineration)

---

**Q:** What is Configuration Drift?
**A:** When a system's actual configuration deviates from the approved baseline over time

---

**Q:** What is a Change Advisory Board (CAB)?
**A:** Group that reviews and approves proposed changes to IT systems before implementation

---

**Q:** What is the primary reason for separating development, test, and production environments?
**A:** Prevent untested changes from affecting production; no production data in dev/test
