# CISSP Formulas Reference

---

## Risk Quantification (Domain 1)

### Core Risk Formulas

| Formula | Calculation | Notes |
|---|---|---|
| **SLE** (Single Loss Expectancy) | `Asset Value × Exposure Factor (EF)` | Dollar loss from a single event |
| **ALE** (Annual Loss Expectancy) | `SLE × ARO` | Expected annual cost of a threat |
| **ARO** (Annualized Rate of Occurrence) | Given (e.g., 0.5 = once every 2 years) | How often threat occurs per year |
| **EF** (Exposure Factor) | % of asset destroyed (0–1) | 1.0 = total loss, 0.5 = 50% loss |
| **Residual Risk** | `Total Risk − Controls Gap` | Risk remaining after controls |
| **Total Risk** | `Threats × Vulnerabilities × Asset Value` | Pre-control risk |
| **Controls Gap** | `Total Risk − Residual Risk` | Risk reduced by controls |

### Risk Formula Worked Example

```
Scenario: Web server (AV = $100,000) hit by ransomware 3x per year (ARO = 3).
Each attack destroys 40% of value (EF = 0.4).

SLE = $100,000 × 0.4 = $40,000
ALE = $40,000 × 3 = $120,000/year

If control costs $80,000/year → WORTH IT (saves $40,000 net)
```

### Safeguard Cost-Benefit Analysis

```
Value of Safeguard = ALE(before) − ALE(after) − Annual Cost of Safeguard
```
> Implement if Value > 0 (positive ROI)

---

## Availability / Reliability Metrics (Domains 1, 7)

| Metric | Formula | What It Measures |
|---|---|---|
| **MTBF** (Mean Time Between Failures) | `Total Uptime ÷ Number of Failures` | How reliable a system is |
| **MTTF** (Mean Time to Failure) | `Total Uptime ÷ Number of Failures` | Non-repairable systems |
| **MTTR** (Mean Time to Repair) | `Total Repair Time ÷ Number of Repairs` | How fast you recover |
| **Availability** | `MTBF ÷ (MTBF + MTTR)` | % uptime (99.9% = "three nines") |

### Example
```
System ran 1000 hours with 4 failures, 8 hours total repair time:
MTBF = 1000 ÷ 4 = 250 hours
MTTR = 8 ÷ 4 = 2 hours
Availability = 250 ÷ (250 + 2) = 99.2%
```

---

## BCP/DRP Time Objectives (Domains 1, 7)

| Term | Definition | Relationship |
|---|---|---|
| **RTO** (Recovery Time Objective) | Max time to restore a system after failure | RTO < MTD |
| **RPO** (Recovery Point Objective) | Max data age at point of recovery (how much data you can lose) | Lower RPO = more backups |
| **MTD** (Maximum Tolerable Downtime) | Max time business can survive without system | Must be > RTO |
| **WRT** (Work Recovery Time) | Time to restore data after system is back | RTO + WRT ≤ MTD |
| **SDO** (Service Delivery Objective) | Minimum service level during recovery | — |

### MTD Classification
| Time | Criticality |
|---|---|
| Minutes to hours | Critical |
| 24 hours | Urgent |
| 72 hours | Important |
| 7 days | Normal |
| 30 days | Non-essential |

---

## Cryptography Key Sizes (Domain 3)

| Algorithm | Type | Key Size | Notes |
|---|---|---|---|
| DES | Symmetric | 56-bit | Broken — do not use |
| 3DES | Symmetric | 112/168-bit | Deprecated but still tested |
| AES | Symmetric | 128/192/256-bit | Current standard |
| RSA | Asymmetric | 2048+ bit | Public-key encryption |
| ECC | Asymmetric | 256-bit ≈ RSA 3072 | Efficient for mobile |
| RC4 | Symmetric stream | 40–2048-bit | Broken — do not use |
| Blowfish | Symmetric | 32–448-bit | Replaced by AES |

---

## Access Control (Domain 5)

| Model | Formula/Rule | Notes |
|---|---|---|
| **Bell-LaPadula** | No Read Up, No Write Down | Confidentiality model |
| **Biba** | No Read Down, No Write Up | Integrity model |
| **Clark-Wilson** | CDI → TP → CDI (via IVP) | Integrity via well-formed transactions |
| **Brewer-Nash** | No conflict of interest | Chinese Wall model |

---

## Network Subnetting (Domain 4)

| CIDR | Subnet Mask | Hosts |
|---|---|---|
| /24 | 255.255.255.0 | 254 |
| /25 | 255.255.255.128 | 126 |
| /26 | 255.255.255.192 | 62 |
| /27 | 255.255.255.224 | 30 |
| /28 | 255.255.255.240 | 14 |

---

## Security Testing (Domain 6)

```
True Positive (TP)  = Correctly detected attack
True Negative (TN)  = Correctly ignored legitimate traffic
False Positive (FP) = Alert on legitimate traffic (nuisance)
False Negative (FN) = Missed actual attack (dangerous)

Detection Rate = TP ÷ (TP + FN)
False Alarm Rate = FP ÷ (FP + TN)
```

---

## Quick Reference Card

```
SLE  = AV × EF
ALE  = SLE × ARO
Residual Risk = Total Risk − Controls Gap
MTBF = Total Uptime ÷ Failures
MTTR = Total Repair Time ÷ Repairs
Availability = MTBF ÷ (MTBF + MTTR)
RTO < MTD
```
