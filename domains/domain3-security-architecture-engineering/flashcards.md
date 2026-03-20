# Domain 3 — Security Architecture and Engineering Flashcards

---

**Q:** What does Bell-LaPadula protect?
**A:** Confidentiality — "No Read Up, No Write Down"

---

**Q:** What does Biba protect?
**A:** Integrity — "No Read Down, No Write Up" (opposite of Bell-LaPadula)

---

**Q:** What is Clark-Wilson's focus?
**A:** Integrity via well-formed transactions; uses CDI, UDI, IVP, and TP

---

**Q:** What is the Brewer-Nash model?
**A:** Chinese Wall model — prevents conflict of interest; subjects can't access competitor data

---

**Q:** What is the Trusted Computing Base (TCB)?
**A:** All hardware, software, and firmware that enforces the security policy of a system

---

**Q:** What is a Reference Monitor?
**A:** Abstract concept that enforces access between subjects and objects; tamper-proof; verifiable

---

**Q:** What are the three properties a Security Kernel must have?
**A:** Complete (enforces ALL accesses), Isolated (tamper-proof), Verifiable (auditable)

---

**Q:** What is the TCSEC Orange Book and what are its levels?
**A:** US Trusted Computer System Evaluation Criteria; D (minimal) → C1, C2 → B1, B2, B3 → A1 (verified)

---

**Q:** What is Common Criteria and what are its assurance levels?
**A:** International security evaluation standard (ISO 15408); EAL 1–7 (7 = highest assurance)

---

**Q:** What is the difference between symmetric and asymmetric cryptography?
**A:** Symmetric = same key for encrypt/decrypt (fast); Asymmetric = key pair: public + private (slow, non-repudiation)

---

**Q:** What is DES and why is it no longer used?
**A:** Data Encryption Standard; 56-bit key; broken — vulnerable to brute force

---

**Q:** What replaced DES?
**A:** AES (Advanced Encryption Standard) — based on Rijndael; 128/192/256-bit keys

---

**Q:** What key sizes does AES support?
**A:** 128-bit, 192-bit, and 256-bit

---

**Q:** What RSA key size is considered the current minimum?
**A:** 2048-bit

---

**Q:** What problem does Diffie-Hellman solve?
**A:** Key exchange over an insecure channel; does NOT provide encryption itself

---

**Q:** What is the output size of MD5?
**A:** 128-bit (broken for collision resistance — don't use for crypto)

---

**Q:** What is the output size of SHA-1?
**A:** 160-bit (deprecated — broken)

---

**Q:** What is the current recommended hash algorithm?
**A:** SHA-256 (part of SHA-2 family)

---

**Q:** What do digital signatures provide?
**A:** Authentication, Integrity, Non-repudiation

---

**Q:** Which key is used to SIGN a digital signature?
**A:** Sender's PRIVATE key (recipient verifies with sender's PUBLIC key)

---

**Q:** What is a Certificate Authority (CA)?
**A:** Issues and digitally signs X.509 certificates binding identities to public keys

---

**Q:** What is a CRL?
**A:** Certificate Revocation List — list of certificates revoked before their expiration date

---

**Q:** What is OCSP?
**A:** Online Certificate Status Protocol — real-time certificate validity check (alternative to CRL)

---

**Q:** What is hybrid cryptography?
**A:** Uses asymmetric crypto to exchange a symmetric session key; symmetric key then encrypts data (e.g., TLS)

---

**Q:** What fire suppression is MOST RECOMMENDED for data centers?
**A:** Pre-action sprinkler system (two-stage; won't discharge without heat confirmation)

---

**Q:** What class of fire is electrical equipment?
**A:** Class C — suppress with CO₂ or gas (NEVER use water)

---

**Q:** What is the FM-200?
**A:** The most common replacement for Halon fire suppression agent

---

**Q:** What is a Trusted Platform Module (TPM)?
**A:** Hardware chip on motherboard that stores and processes cryptographic keys; used by BitLocker

---

**Q:** What is a Hardware Security Module (HSM)?
**A:** Dedicated tamper-resistant hardware device for cryptographic key storage and operations

---

**Q:** What is TEMPEST?
**A:** US government standard for protecting against electromagnetic emanation eavesdropping

---

**Q:** What is a Faraday cage used for?
**A:** Shields equipment from electromagnetic interference and emanation attacks

---

**Q:** What is ECB mode and why should it be avoided?
**A:** Electronic Codebook — encrypts blocks independently; same plaintext = same ciphertext; reveals patterns

---

**Q:** What is CBC mode?
**A:** Cipher Block Chaining — each block XOR'd with previous ciphertext; most commonly used; errors propagate

---

**Q:** What is a TOCTOU attack?
**A:** Time of Check to Time of Use — race condition where attacker modifies resource between check and use

---

**Q:** What is steganography?
**A:** Hiding data within another file (image, audio) — concealment, not encryption
