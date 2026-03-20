# Domain 4 — Communication and Network Security Flashcards

---

**Q:** What does the OSI mnemonic "All People Seem To Need Data Processing" represent?
**A:** Application (7), Presentation (6), Session (5), Transport (4), Network (3), Data Link (2), Physical (1)

---

**Q:** At which OSI layer do routers operate?
**A:** Layer 3 — Network

---

**Q:** At which OSI layer do switches operate?
**A:** Layer 2 — Data Link

---

**Q:** At which OSI layer do hubs operate?
**A:** Layer 1 — Physical

---

**Q:** What is the difference between a hub and a switch?
**A:** Hub = broadcasts to all ports (Layer 1); Switch = sends only to the destination MAC address (Layer 2)

---

**Q:** What is the difference between TCP and UDP?
**A:** TCP = connection-oriented, reliable, ordered; UDP = connectionless, best-effort, faster

---

**Q:** What are the three steps of the TCP handshake?
**A:** SYN → SYN-ACK → ACK

---

**Q:** What protocol does ping use?
**A:** ICMP (Internet Control Message Protocol)

---

**Q:** What is a Broadcast Domain?
**A:** Set of systems that receive broadcasts from each other; separated by routers

---

**Q:** What is a Collision Domain?
**A:** Set of systems that could cause a collision if transmitting simultaneously; separated by switches

---

**Q:** What wireless security protocol should you use today?
**A:** WPA3 (or WPA2 if WPA3 unavailable); WEP is completely broken

---

**Q:** Why is WEP broken?
**A:** Uses RC4 with weak IV (Initialization Vector); vulnerable to statistical attacks (FMS attack)

---

**Q:** What does 802.1X provide?
**A:** Port-based network access control; requires authentication before network access granted

---

**Q:** What is the difference between RADIUS and TACACS+?
**A:** RADIUS uses UDP, encrypts only password; TACACS+ uses TCP, encrypts entire packet, separates AAA

---

**Q:** What does EAP stand for and what is it used for?
**A:** Extensible Authentication Protocol — authentication framework; supports multiple auth methods

---

**Q:** What is a DMZ?
**A:** Demilitarized Zone — network segment between external internet and internal network for public-facing services

---

**Q:** What is a Bastion Host?
**A:** Hardened, exposed host directly accessible from the internet

---

**Q:** What type of firewall tracks connection state?
**A:** Stateful inspection firewall (knows whether packet is part of established session)

---

**Q:** What does a WAF protect against?
**A:** Web application attacks (OWASP Top 10) — operates at Layer 7

---

**Q:** What is the difference between IPSec Transport and Tunnel mode?
**A:** Transport = encrypts payload only; Tunnel = encrypts entire original packet (used for VPNs)

---

**Q:** What is the difference between AH and ESP in IPSec?
**A:** AH = authentication + integrity, no encryption; ESP = encryption + authentication

---

**Q:** What does SSL/TLS use for key exchange vs. data encryption?
**A:** Asymmetric (RSA/ECC) for key exchange; symmetric (AES) for data encryption — hybrid

---

**Q:** What is DNS poisoning?
**A:** Attacker corrupts DNS cache to redirect traffic to malicious IP addresses

---

**Q:** What is DNSSEC?
**A:** DNS Security Extensions — adds digital signatures to DNS records to prevent spoofing

---

**Q:** What is a SYN flood attack?
**A:** DoS attack sending many SYN packets without completing handshake; exhausts server half-open connection table

---

**Q:** What is ARP spoofing?
**A:** Attacker sends fake ARP replies associating their MAC address with a legitimate IP; enables MITM

---

**Q:** What is war driving?
**A:** Driving around with a laptop/device to discover and map wireless access points

---

**Q:** What port does HTTPS use?
**A:** 443

---

**Q:** What port does SSH use?
**A:** 22

---

**Q:** What port does DNS use?
**A:** 53 (UDP for queries, TCP for zone transfers)

---

**Q:** What is SFTP and how does it differ from FTPS?
**A:** SFTP = SSH File Transfer Protocol (runs over SSH, port 22); FTPS = FTP with TLS (port 990)

---

**Q:** What is the difference between unicast, multicast, and broadcast?
**A:** Unicast = one-to-one; Multicast = one-to-many (specific group); Broadcast = one-to-all

---

**Q:** What is DKIM?
**A:** DomainKeys Identified Mail — validates that email was sent from the claimed domain via digital signature

---

**Q:** What is DMARC?
**A:** Domain-based Message Authentication, Reporting and Conformance — policy combining SPF + DKIM

---

**Q:** What is Zero Trust?
**A:** "Never trust, always verify" — no implicit trust based on network location; verify every request

---

**Q:** What is the purpose of network micro-segmentation?
**A:** Fine-grained isolation at workload level to limit lateral movement in case of breach
