# Domain 4 — Communication and Network Security

**Exam Weight: 13%**

---

## 4.1 OSI Model

**Mnemonic**: **All People Seem To Need Data Processing**

| Layer | # | PDU | Protocols | Devices |
|---|---|---|---|---|
| Application | 7 | Data | HTTP, FTP, SMTP, DNS, SNMP, Telnet, LDAP | Gateways |
| Presentation | 6 | Data | SSL/TLS, JPEG, MPEG, ASCII | — |
| Session | 5 | Data | NetBIOS, RPC, SQL, NFS | — |
| Transport | 4 | Segment | TCP, UDP | — |
| Network | 3 | Packet | IP, ICMP, IGMP, IPSec, OSPF | Routers |
| Data Link | 2 | Frame | Ethernet, MAC, PPP, Frame Relay, ATM | Switches, Bridges |
| Physical | 1 | Bit | Cables, fiber, wireless signal | Hubs, Repeaters |

### TCP vs. UDP
| Feature | TCP | UDP |
|---|---|---|
| Connection | Connection-oriented (3-way handshake) | Connectionless |
| Reliability | Guaranteed delivery, ordering, error checking | Best-effort, no guarantee |
| Speed | Slower | Faster |
| Use | HTTP, SMTP, FTP | DNS, DHCP, streaming, VoIP |

### TCP 3-Way Handshake
1. **SYN** — Client initiates
2. **SYN-ACK** — Server acknowledges
3. **ACK** — Client confirms; connection established

---

## 4.2 TCP/IP Model

| Layer | OSI Equivalent | Protocols |
|---|---|---|
| Application | 5–7 | HTTP, FTP, SMTP, DNS |
| Transport | 4 | TCP, UDP |
| Internet | 3 | IP, ICMP, ARP |
| Network Access | 1–2 | Ethernet, Wi-Fi |

---

## 4.3 Network Devices and Their Layers

| Device | OSI Layer | Function |
|---|---|---|
| **Repeater** | Layer 1 | Amplifies signal; extends range |
| **Hub** | Layer 1 | Multi-port repeater; broadcasts to all ports |
| **Bridge** | Layer 2 | Forwards traffic between segments using MAC |
| **Switch** | Layer 2 | Multi-port bridge; forwards to specific MAC |
| **Router** | Layer 3 | Routes packets between networks using IP |
| **Gateway** | Layer 7 | Protocol translation between different networks |
| **Firewall** | Layers 3–7 | Traffic filtering by rules |
| **IDS/IPS** | Layers 3–7 | Detection (IDS) / Prevention (IPS) of attacks |

### Broadcast vs. Collision Domain
- **Broadcast Domain** — Set of systems that receive a broadcast from each other (separated by routers)
- **Collision Domain** — Set of systems that could cause collision if transmitting simultaneously (separated by switches)
- More systems in collision domain = more congestion

---

## 4.4 Protocols and Their Security Implications

### Common Protocols
| Protocol | Port | Secure? | Notes |
|---|---|---|---|
| HTTP | 80 | No | Use HTTPS (443) instead |
| HTTPS | 443 | Yes | HTTP + TLS |
| FTP | 20/21 | No | Use SFTP (22) or FTPS (990) |
| SSH | 22 | Yes | Encrypted remote access |
| Telnet | 23 | No | Never use; use SSH |
| SMTP | 25 | No (by default) | Email; use SMTPS (465/587) |
| DNS | 53 | No (by default) | Use DNSSEC |
| DHCP | 67/68 | No | Vulnerable to rogue servers |
| SNMP | 161/162 | No (v1/v2) | SNMPv3 adds auth/encryption |
| LDAP | 389 | No | Use LDAPS (636) |
| RDP | 3389 | No (by default) | Restrict and use VPN |
| ICMP | — | N/A | Ping, traceroute; can be misused |

### DNS Security Issues
- **DNS Poisoning/Spoofing** — Attacker modifies DNS cache to redirect traffic
- **DNSSEC** — Adds digital signatures to DNS responses to prevent spoofing

---

## 4.5 Network Topologies

| Topology | Description | Pros / Cons |
|---|---|---|
| Bus | All nodes on single cable | Simple; single point of failure |
| Star | All connected to central device | Easier troubleshooting; hub is SPOF |
| Ring | Closed loop; tokens pass around | Efficient; one failure can break ring |
| Mesh | All nodes interconnected | Highly redundant; expensive |
| Tree | Hierarchical bus branches | Scalable; root is SPOF |

---

## 4.6 LAN and WAN Technologies

### LAN Transmission Methods
- **Unicast** — Single source to single destination
- **Multicast** — Source to multiple specific destinations
- **Broadcast** — Source to all nodes in network

### WAN Technologies
| Technology | Notes |
|---|---|
| ISDN | PRI = 1.544 Mbps (T1); BRI = 128 Kbps |
| T1/T3 | T1 = 1.544 Mbps (24 channels); T3 = 44.7 Mbps |
| Frame Relay | Packet-switched; virtual circuits |
| ATM | Fixed 53-byte cells; supports QoS |
| MPLS | Label-switched; QoS support |
| DSL | xDSL variants; distance-limited |
| Cable | Coax; shared bandwidth |

### FDDI
- Fiber Distributed Data Interface
- Token-passing dual ring; traffic flows opposite directions
- Fault tolerant (dual ring allows recovery)

---

## 4.7 Wireless Networking

### Wireless Standards
| Standard | Frequency | Max Speed | Notes |
|---|---|---|---|
| 802.11a | 5 GHz | 54 Mbps | Less interference |
| 802.11b | 2.4 GHz | 11 Mbps | Older |
| 802.11g | 2.4 GHz | 54 Mbps | Common; backward compat |
| 802.11n (Wi-Fi 4) | 2.4/5 GHz | 600 Mbps | MIMO |
| 802.11ac (Wi-Fi 5) | 5 GHz | 3.5 Gbps | Common today |
| 802.11ax (Wi-Fi 6) | 2.4/5/6 GHz | 9.6 Gbps | Latest |

### Wireless Security Protocols
| Protocol | Security | Notes |
|---|---|---|
| WEP | Broken | RC4; vulnerable to FMS attack; never use |
| WPA | Weak | TKIP; vulnerable |
| WPA2 | Good | AES/CCMP; still widely deployed |
| WPA3 | Best | SAE (Simultaneous Authentication of Equals); current standard |

### Wireless Attacks
- **War Driving** — Driving around to find open/weak Wi-Fi APs
- **Evil Twin** — Rogue AP mimicking legitimate one
- **Deauth Attack** — Forcing clients off AP by spoofed deauth frames
- **WPS Attack** — Brute-forcing 8-digit WPS PIN
- **Replay Attack** — Capturing and resending auth packets
- **SSID Hiding** — Security through obscurity; not effective
- **MAC Filtering** — Easily bypassed by MAC spoofing

### Wireless Authentication
- **802.1X** — Port-based network access control; uses RADIUS
- **EAP** (Extensible Authentication Protocol) — Framework for authentication methods
- **RADIUS** — Remote Authentication Dial-In User Service
- **TACACS+** — Similar to RADIUS; Cisco-preferred; encrypts entire packet

---

## 4.8 Firewalls

| Type | OSI Layer | Capability |
|---|---|---|
| Packet Filter | Layer 3 | Filter by IP/port; stateless; fast |
| Stateful Inspection | Layer 3–4 | Tracks connection state; better than packet filter |
| Application Proxy | Layer 7 | Deep inspection; understands application protocols |
| NGFW (Next-Gen) | Layers 3–7 | Combines stateful + application inspection + IPS + DPI |
| WAF (Web App Firewall) | Layer 7 | Web application protection (OWASP threats) |

### Firewall Placement
- **Bastion Host** — Exposed host directly accessible from internet; hardened
- **DMZ** (Demilitarized Zone) — Network segment between external and internal networks
- **Screened Subnet** — DMZ protected by two firewalls

---

## 4.9 VPNs and Tunneling

| Protocol | Layer | Notes |
|---|---|---|
| IPSec | Layer 3 (Network) | Strong; site-to-site VPNs; AH + ESP headers |
| SSL/TLS | Layer 4–7 | Remote access VPN; clientless web-based |
| L2TP | Layer 2 | Tunneling only; pair with IPSec for security |
| PPTP | Layer 2 | Obsolete; weak |
| OpenVPN | Layer 3–7 | Open source; uses TLS |

### IPSec Modes
- **Transport Mode** — Encrypts payload only; protects end-to-end
- **Tunnel Mode** — Encrypts entire packet (new IP header added); used for VPNs

### IPSec Headers
- **AH** (Authentication Header) — Authentication + integrity; no encryption
- **ESP** (Encapsulating Security Payload) — Encryption + authentication

---

## 4.10 Network Authentication Protocols

| Protocol | Description |
|---|---|
| **PAP** | Password Authentication Protocol; sends passwords in plaintext; avoid |
| **CHAP** | Challenge-Handshake Auth Protocol; uses challenge-response; periodic re-auth |
| **MS-CHAP** | Microsoft version of CHAP |
| **EAP** | Extensible Authentication Protocol; framework (supports many auth methods) |
| **RADIUS** | Centralized AAA; UDP; encrypts only password |
| **TACACS+** | Cisco; TCP; encrypts entire packet; separates AAA functions |
| **Kerberos** | Ticket-based; mutual authentication; KDC issues tickets |
| **LDAP** | Directory protocol; basis for Active Directory |

---

## 4.11 Network Attacks

### Common Attacks
| Attack | Description |
|---|---|
| **DoS/DDoS** | Overwhelm target with traffic to deny service |
| **SYN Flood** | Incomplete TCP handshakes exhaust server resources |
| **Smurf Attack** | ICMP broadcast with spoofed source = amplified DoS |
| **MITM** | Intercept/alter traffic between two parties |
| **ARP Spoofing** | Associate attacker MAC with legitimate IP |
| **DNS Poisoning** | Corrupt DNS cache to redirect traffic |
| **Replay Attack** | Capture and re-send authentication tokens |
| **Sniffing/Eavesdropping** | Capture network traffic passively |
| **Port Scanning** | Enumerate open ports and services |
| **IP Spoofing** | Forge source IP in packets |
| **Session Hijacking** | Take over established TCP session |

---

## 4.12 Email Security

| Technology | Purpose |
|---|---|
| S/MIME | Email encryption and digital signing (certificate-based) |
| PGP | Email encryption (web of trust) |
| DKIM | Domain Keys Identified Mail — validates email sender domain |
| SPF | Authorized mail servers for a domain |
| DMARC | Policy combining SPF + DKIM; specifies what to do with failures |

### Email Threats
- **Phishing** — Fraudulent emails to steal credentials/data
- **Spear Phishing** — Targeted phishing against specific person
- **Whaling** — Phishing targeting executives
- **Vishing** — Voice phishing
- **Smishing** — SMS phishing
- **SPAM** — Unsolicited bulk email

---

## 4.13 Network Architecture Concepts

### Zero Trust Architecture
- "Never trust, always verify" — no implicit trust based on network location
- Micro-segmentation; identity-based access control
- Verify explicitly; least privilege access; assume breach

### Software Defined Networking (SDN)
- Separates control plane from data plane
- Centralized network management via software controller
- **SDN benefits**: flexibility, automation, centralized policy

### Network Segmentation
- **VLAN** — Logical network segment (Layer 2); isolated broadcast domains
- **Micro-segmentation** — Fine-grained isolation (workload-level)
- **DMZ** — Isolated segment for public-facing services
- Purpose: Limit blast radius of breach; enforce least privilege at network level

---

## 4.14 2024 Exam Updates (Domain 4)

- **SASE (Secure Access Service Edge)** — added to 2024 outline; converged networking + security delivered as cloud service; combines SD-WAN with ZTNA, CASB, FWaaS, SWG
- **Zero Trust Network Access (ZTNA)** — identity-based VPN replacement; verify before connect
- **5G security** considerations added
- **SD-WAN security** — software-defined WAN with centralized control; security concerns around traffic routing and misconfigs

## Key Takeaways for Exam

- OSI: All People Seem To Need Data Processing (7→1)
- Switches operate at Layer 2; Routers at Layer 3
- WEP is broken; use WPA3; WPA2 still acceptable
- RADIUS encrypts only password; TACACS+ encrypts everything
- IPSec: AH = auth only; ESP = auth + encryption
- Stateful firewalls track connection state; packet filters don't
- WAF protects web apps (OWASP attacks)
- DNS poisoning redirects traffic via corrupt cache
- CHAP re-authenticates periodically; PAP sends plaintext
- TCP = connection-oriented (3-way handshake); UDP = connectionless
