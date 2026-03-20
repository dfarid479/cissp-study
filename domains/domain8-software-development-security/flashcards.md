# Domain 8 — Software Development Security Flashcards

---

**Q:** At what SDLC phase should security requirements be defined?
**A:** Requirements phase — the very beginning; security must be built in, not bolted on

---

**Q:** What is "shift-left" security?
**A:** Moving security testing earlier in the development lifecycle; cheaper and easier to fix flaws early

---

**Q:** What is DevSecOps?
**A:** Integration of security into every phase of the DevOps CI/CD pipeline

---

**Q:** What is SAST?
**A:** Static Application Security Testing — analyzes source code without executing; finds logic flaws, hardcoded secrets

---

**Q:** What is DAST?
**A:** Dynamic Application Security Testing — tests running application from outside; finds runtime vulnerabilities

---

**Q:** What is fuzzing?
**A:** Sending unexpected, random, or malformed input to an application to find crashes and vulnerabilities

---

**Q:** What is SQL Injection?
**A:** Inserting malicious SQL commands through input fields to manipulate a database

---

**Q:** What is the best defense against SQL injection?
**A:** Parameterized queries (prepared statements); input validation; stored procedures

---

**Q:** What is XSS (Cross-Site Scripting)?
**A:** Injecting malicious scripts into web pages viewed by other users

---

**Q:** What are the two types of XSS?
**A:** Stored XSS (script saved in database, affects all viewers); Reflected XSS (script in URL, affects individual)

---

**Q:** What is the best defense against XSS?
**A:** Output encoding; Content Security Policy (CSP) headers; input validation

---

**Q:** What is CSRF?
**A:** Cross-Site Request Forgery — tricks authenticated user into submitting malicious request to trusted site

---

**Q:** How do you prevent CSRF?
**A:** CSRF tokens in forms; SameSite cookie attribute; referrer validation

---

**Q:** What is a Buffer Overflow?
**A:** Writing data beyond allocated memory buffer; can overwrite adjacent memory and execute arbitrary code

---

**Q:** What is TOCTOU?
**A:** Time of Check to Time of Use — race condition where attacker modifies a resource between check and use

---

**Q:** What is the OWASP Top 10 #1 risk (as of 2021)?
**A:** Broken Access Control

---

**Q:** What is #3 on the OWASP Top 10?
**A:** Injection (SQL, command, LDAP, etc.)

---

**Q:** What is a Logic Bomb?
**A:** Malicious code that executes when a specific condition is met; often planted by a malicious insider

---

**Q:** What is a Backdoor?
**A:** Unauthorized access mechanism left in software; bypasses normal authentication

---

**Q:** What is a WAF and is it a permanent fix?
**A:** Web Application Firewall — filters HTTP traffic; it's a COMPENSATING CONTROL, not a fix for insecure code

---

**Q:** What is the Waterfall model's biggest security weakness?
**A:** Security testing happens at the end; flaws are discovered late and expensive to fix

---

**Q:** What is Agile's approach to security?
**A:** Security integrated into each sprint; DevSecOps mindset; continuous testing

---

**Q:** What is Content Security Policy (CSP)?
**A:** HTTP response header that restricts browser from loading unauthorized resources; effective against XSS

---

**Q:** What is HSTS?
**A:** HTTP Strict Transport Security — forces browser to use HTTPS only; prevents downgrade attacks

---

**Q:** What is database aggregation?
**A:** Combining non-sensitive data elements to derive more sensitive information

---

**Q:** What is database inference?
**A:** Deducing sensitive information from query results that are individually non-sensitive

---

**Q:** What is polyinstantiation?
**A:** Allowing multiple database records with the same key at different classification levels to prevent inference

---

**Q:** What does a code review find that DAST cannot?
**A:** Logic flaws, hardcoded credentials, security design errors in source code

---

**Q:** What is directory traversal?
**A:** Using `../` sequences in input to access files outside the intended web root directory

---

**Q:** What is the difference between validation (whitelist) and sanitization (blacklist)?
**A:** Whitelist = allow only known good input (preferred); Blacklist = block known bad (can be bypassed)

---

**Q:** What security header prevents clickjacking?
**A:** X-Frame-Options (or Content-Security-Policy frame-ancestors directive)
