# ASNS End-Semester: Final Topic Checklist

## Unit 1 – Security Fundamentals

- [x] CIA Triad – Confidentiality, Integrity, Availability.
- [x] Security goals and principles.
- [x] Security services and security mechanisms.
- [x] Security attacks – Passive and Active.
- [x] Communication security and secure system design.
- [x] Cryptography and Steganography. (Steganography covered; general cryptography not explicitly explained.)
- [x] Cryptanalysis.
- [x] Symmetric vs Asymmetric encryption.
- [x] Public and Private keys.
- [x] Intruders, viruses, worms and related threats.

**Reference:**
- Stallings – Chapter 1 (Full).
- Stallings – Chapter 2 (Section 2.1).

## Unit 2 – Classical Encryption Techniques

- [x] Substitution ciphers.
  - [x] Caesar Cipher.
  - [x] Modified Caesar Cipher.
  - [x] Monoalphabetic Cipher.
  - [x] Playfair Cipher.
  - [x] Vigenère Cipher.
  - [x] Vernam Cipher.
  - [x] One-Time Pad.
  - [x] Hill Cipher.
- [x] Transposition ciphers.
- [x] Cryptanalysis of classical ciphers.
- [x] Stream ciphers.
- [x] Block ciphers.
- [x] Pseudorandom numbers – Overview.

**Reference:**
- Stallings – Chapter 2 (Full).
- Stallings – Chapter 7 (Stream cipher and pseudorandom number overview).

## Unit 3 – DES and Block Cipher Algorithms

- [x] Modern block cipher principles.
- [x] Confusion and Diffusion (Shannon's theory).
- [x] Feistel structure.
- [x] DES algorithm.
  - [x] Initial and Final Permutation.
  - [x] 16 rounds. (Only the number of rounds is noted.)
  - [x] Expansion permutation.
  - [x] XOR operation.
  - [x] S-Boxes.
  - [x] Key generation.
- [x] Strength and weaknesses of DES.
- [x] Double DES.
- [x] Triple DES.
- [x] Block cipher modes of operation:
  - [x] ECB.
  - [x] CBC.
  - [x] CFB.
  - [x] OFB.
  - [x] CTR.
- [x] AES algorithm.

**Reference:**
- Stallings – Chapter 3 (Full).
- Stallings – Chapter 6 (Full).
- Stallings – Chapter 5 (AES; additional chapter).

## Unit 4 – IDEA Algorithm

- [x] Introduction and working of IDEA.
- [x] Block size and key size.
- [x] Key generation.
- [x] Eight rounds.
- [x] Subkey distribution.
- [x] Mathematical operations.
- [x] Encryption and decryption.
- [x] Strength of IDEA.

**Reference:**
- Separate preparation required. Do not assume that the selected Stallings chapters cover IDEA.

## Unit 5 – Number Theory and RSA

- [x] Euclidean algorithm.
- [x] GCD and coprime numbers.
- [x] Modular arithmetic.
- [x] Prime numbers.
- [x] Euler's Totient Function.
- [x] Modular multiplicative inverse.
- [x] Public-key cryptography principles.
- [x] RSA algorithm.
  - [x] Key generation.
  - [x] Public and private keys.
  - [x] Encryption.
  - [x] Decryption.
  - [x] Numerical problems.

**Reference:**
- Stallings – Chapter 4 (Euclidean algorithm).
- Stallings – Chapter 8 (Essential number theory sections).
- Stallings – Chapter 9 (Full).

## Unit 6 – Diffie-Hellman and Digital Signatures

- [x] Diffie-Hellman Key Exchange.
- [x] Primitive roots.
- [x] Public values.
- [x] Shared secret key generation.
- [x] Man-in-the-Middle attack.
- [x] Digital signatures.
- [x] Authentication.
- [x] Integrity.
- [x] Non-repudiation.
- [x] RSA Digital Signature.
- [xs] DSS (Digital Signature Standard).

**Reference:**
- Stallings – Chapter 10 (Full).
- Stallings – Chapter 13 (Except 13.3).

## Unit 7 – Hash Functions and Message Authentication

- [x] Hash functions and their properties.
- [x] Message digest. (Hash value is covered.)
- [x] Collision resistance.
- [x] Preimage and second-preimage resistance. (Preimage covered; second-preimage missing.)
- [x] SHA algorithm.
- [x] SHA-512:
  - [x] Padding.
  - [x] Message schedule.
  - [x] Initial hash values.
  - [x] 80 rounds.
  - [x] Compression function.
- [x] Message Authentication Code (MAC).
- [x] HMAC.
  - [x] HMAC structure.
  - [x] ipad and opad.
  - [x] Key processing.
  - [x] Working of HMAC.

**Reference:**
- Stallings – Chapter 11 (Full).
- Stallings – Chapter 12 (Full).

## Unit 8 – Key Management and Authentication

- [x] Symmetric key distribution.
- [x] Public key distribution.
- [x] Public-Key Authority.
- [x] Digital Certificates.
- [x] X.509 Certificates.
- [x] Certificate Authority (CA).
- [x] Certificate Revocation.
- [x] User authentication.
- [x] Kerberos:
  - [x] Authentication Server (AS).
  - [x] Ticket Granting Server (TGS).
  - [x] Ticket Granting Ticket (TGT).
  - [x] Service Ticket.
  - [x] Kerberos message exchange.

**Reference:**
- Stallings – Chapter 14 (Sections 14.1–14.4).
- Stallings – Chapter 15 (Only 15.3).

## Unit 9 – IP Security (IPSec)

- [x] Introduction to IP Security.
- [x] IPSec architecture.
- [x] Transport Mode.
- [x] Tunnel Mode.
- [x] Authentication Header (AH).
- [x] Encapsulating Security Payload (ESP).
- [x] Security Association (SA).
- [x] Security Association Database (SAD).
- [x] Security Policy Database (SPD).
- [x] Internet Key Exchange (IKE).
- [x] IKE phases.
- [x] AH vs ESP comparison.

**Not Importatnt**
- Replay protection.
- Combining Security Associations.
- ISAKMP.
- Oakley and SKEME overview.
- Nonces and Cookies.
- Perfect Forward Secrecy (PFS).

**Reference:**
- Forouzan – Chapter 18 (Full).
- Stallings – Chapter 19 (Additional reference).

## Unit 10 – SSL, TLS and Web Security

- [x] Web security requirements.
- [x] SSL architecture.
- [x] SSL Record Protocol.
- [x] SSL Handshake Protocol.
- [x] Change Cipher Spec Protocol.
- [x] Alert Protocol.
- [x] SSL session and connection.
- [x] TLS architecture and working.
- [x] SSL vs TLS.
- [x] Cipher suites.
- [x] Client Hello and Server Hello.
- [x] Key exchange.
- [x] Server and client authentication.
- [x] Handshake completion.
- [x] SSL/TLS handshake diagram.

**Reference:**
- Forouzan – Chapter 17:
  - [ ] 17.1–17.3: Overview/revision.
  - [ ] 17.4: Deep study.
- Stallings – Chapter 16 (Additional reference).

## Unit 11 – Additional Network Security Topics

- [x] VPN – Architecture, working and diagram.
- [x] Firewall design principles.
- [x] Types of Firewalls:
  - [x] Packet Filtering.
  - [x] Stateful Inspection.
  - [x] Application-Level Gateway.
  - [x] Circuit-Level Gateway.
- [x] Intrusion Detection System (IDS).
- [x] Trusted Systems.
- [x] SET (Secure Electronic Transaction).
- [x] Electronic Money.
- [x] WAP Security.
- [x] Malware, viruses and worms.
- [x] TSP (Time-Stamp Protocol).
- [x] SSL vs TSP comparison.

**Reference:**
- Stallings – Chapters 17, 20, 21 and 22 (selected topics).
- Class notes and additional course material for SET, electronic money, VPN and TSP.

---













































# 2. Book Reference Mapping

## William Stallings

- [ ] Chapter 1 – Full.
- [ ] Chapter 2 – Full.
- [ ] Chapter 3 – Full.
- [ ] Chapter 4 – Euclidean Algorithm.
- [ ] Chapter 5 – AES (Additional).
- [ ] Chapter 6 – Full.
- [ ] Chapter 7 – Stream cipher and pseudorandom numbers overview.
- [ ] Chapter 8 – Essential number theory sections (Additional).
- [ ] Chapter 9 – Full.
- [ ] Chapter 10 – Full.
- [ ] Chapter 11 – Full.
- [ ] Chapter 12 – Full.
- [ ] Chapter 13 – Except 13.3.
- [ ] Chapter 14 – Sections 14.1–14.4.
- [ ] Chapter 15 – Only 15.3.

## Forouzan

- [ ] Chapter 17 – Security at the Transport Layer: SSL and TLS.
  - [ ] Sections 17.1–17.3: Read overview.
  - [ ] Section 17.4: Study deeply.
- [ ] Chapter 18 – IP Security (Full).

---

# 3. Important Topics Missing From Original Book Selection

These topics need separate preparation or additional chapters.

- [ ] IDEA – Algorithm, encryption, decryption and key generation.
- [ ] AES – Stallings Chapter 5.
- [ ] SHA-512 – Specific algorithm and its 80 rounds.
- [ ] Number Theory – Essential sections of Stallings Chapter 8.
- [ ] TSP – Time-Stamp Protocol.
- [ ] SET – Secure Electronic Transaction.
- [ ] Electronic Money.
- [ ] Firewall Types and Design Principles.
- [ ] IDS – Intrusion Detection System.
- [ ] Trusted Systems.
- [ ] Malware and Intruders.
- [ ] VPN – Architecture and working.
- [ ] WAP Security.

---

# 4. Final Preparation Priority

## Priority 1 – Must Prepare Thoroughly

- [ ] RSA.
- [ ] DES.
- [ ] Double DES.
- [ ] Triple DES.
- [ ] Block Cipher Modes.
- [ ] IDEA.
- [ ] AES.
- [ ] SHA-512.
- [ ] HMAC.
- [ ] Diffie-Hellman.
- [ ] Digital Signatures.
- [ ] IPSec.
- [ ] AH.
- [ ] ESP.
- [ ] SSL/TLS Handshake.

## Priority 2 – Important

- [ ] Classical Ciphers.
- [ ] Euclidean Algorithm.
- [ ] Number Theory.
- [ ] X.509 Certificates.
- [ ] Kerberos.
- [ ] Key Distribution.
- [ ] IKE.
- [ ] VPN.
- [ ] Firewall Types.

## Priority 3 – Remaining Syllabus

- [ ] CIA Triad.
- [ ] Security Services.
- [ ] Security Attacks.
- [ ] Steganography.
- [ ] Malware.
- [ ] IDS.
- [ ] Trusted Systems.
- [ ] SET.
- [ ] Electronic Money.
- [ ] WAP Security.
- [ ] TSP.

---

# 5. Important Preparation Notes

1. Do not skip Stallings Chapter 8 entirely. Its number theory is important for understanding RSA and Diffie-Hellman.
2. Do not assume the selected chapters cover the entire syllabus. IDEA, AES and additional network security topics need separate preparation.
3. For algorithms, prepare their working diagrams, steps, key sizes, block sizes and numerical examples wherever applicable.
4. Follow the 11 units in the given sequence to maintain conceptual continuity.
