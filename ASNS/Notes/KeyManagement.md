# Unit 8 – Key Management and Authentication

## 1. Symmetric Key Distribution

Symmetric key distribution is the process of securely sharing the same secret key between two users for encryption and decryption.

### Methods of Key Distribution

1. One user physically delivers the secret key to another.
2. A trusted third party delivers the key to both users.
3. A previously shared key is used to send a new key.
4. A Key Distribution Center (KDC) distributes secret keys.

### Using KDC

- KDC is a trusted third party.
- It generates and distributes secret keys to users.
- Users securely communicate using the distributed key.

**Diagram:**

```
      User A              KDC              User B
         |                 |                  |
         |---- Request --->|                  |
         |                 |<--- Request -----|
         |                 |                  |
         |<--- Secret Key--|--- Secret Key -->|
         |                 |                  |
         |<====== Secure Communication =====>|
```

**Advantages:** Fast encryption and suitable for large amounts of data.

**Disadvantage:** Secret keys must be distributed securely.

---

## 2. Public Key Distribution

Public key distribution is the process of sharing public keys between users so they can communicate securely.

### Methods

1. **Public Announcement:** Users openly publish their public keys.
2. **Public Directory:** A trusted directory stores users' public keys.
3. **Public-Key Authority:** A trusted authority provides verified public keys.
4. **Digital Certificates:** A CA issues certificates that prove ownership of public keys.

**Problem:** An attacker may replace a public key with their own.

**Solution:** Use digital certificates and trusted authorities.

---

## 3. Public-Key Authority

A Public-Key Authority is a trusted third party that provides users with verified public keys.

### Working

1. Alice requests Bob's public key from the authority.
2. Authority verifies the request.
3. Authority sends Bob's authenticated public key to Alice.
4. Alice uses the key for secure communication.

**Diagram:**

```
      Alice          Authority          Bob
        |                 |               |
        |-- Request Bob's Key ---------->|
        |                 |               |
        |<-- Verified Public Key ---------|
        |                                 |
        |------ Secure Communication ---->|
```

### Advantages
- Provides authentic public keys.
- Prevents public-key substitution.
- Reduces Man-in-the-Middle attacks.

**Disadvantage:** The authority must be available whenever users need verified keys.

---

## 4. Digital Certificates

A Digital Certificate is an electronic document that connects a user's identity with their public key.

It is issued and digitally signed by a trusted Certificate Authority (CA).

### Main Contents
- Owner's name or identity.
- Public key.
- Certificate serial number.
- Issuer's name (CA).
- Validity period.
- CA's digital signature.

### Working

1. User requests a certificate from a CA.
2. CA verifies the user's identity.
3. CA creates and digitally signs the certificate.
4. User shares the certificate with others.
5. Receiver verifies the CA's signature to trust the certificate.

**Use:** HTTPS websites use digital certificates to prove their identity.

---

## 5. X.509 Certificates

X.509 is an international standard that defines the format of digital certificates used in public-key cryptography.

It is widely used in SSL/TLS and HTTPS.

### Main Fields

1. Version – Certificate format version.
2. Serial Number – Unique certificate number.
3. Issuer – Name of the issuing CA.
4. Subject – Owner of the certificate.
5. Validity – Start and expiry dates.
6. Subject Public Key – Owner's public key.
7. Signature – CA's digital signature.

### Certificate Verification

- Check the CA's digital signature.
- Check the certificate's validity period.
- Verify the hostname or subject identity.
- Check certificate revocation status.

**Important:** X.509 certificates help establish trust between communicating parties.

---

## 6. Certificate Authority (CA)

A Certificate Authority is a trusted organization that issues and manages digital certificates.

### Functions

1. Verifies the identity of certificate applicants.
2. Issues digital certificates.
3. Digitally signs certificates.
4. Renews expired certificates.
5. Revokes invalid or compromised certificates.

### Working

```
       User
         |
    Certificate Request
         |
         v
    +----------+
    |    CA    |
    +----------+
         |
    Verify Identity
         |
         v
   Issue Signed Certificate
         |
         v
       User
```

**Example:** Trusted certificate providers issue certificates used by HTTPS websites.

---

## 7. Certificate Revocation

Certificate revocation means cancelling a digital certificate before its expiry date.

A certificate may be revoked if:
- Private key is compromised.
- Certificate was issued incorrectly.
- Owner's identity or status changes.
- Certificate is no longer trusted.

### Methods of Revocation

1. **CRL (Certificate Revocation List):**
   - A list of revoked certificates maintained by a CA.
   - Users check the list to verify certificate validity.

2. **OCSP (Online Certificate Status Protocol):**
   - Allows users to check certificate status online.
   - Provides information about whether a certificate is valid, revoked, or unknown.

**Purpose:** Prevents the use of compromised or invalid certificates.

---

## 8. User Authentication

User authentication is the process of verifying the identity of a person before allowing access to a system or network.

### Authentication Methods

1. **Something You Know:** Password or PIN.
2. **Something You Have:** Smart card or security token.
3. **Something You Are:** Fingerprint or face recognition.

### Types

- Password-based authentication.
- Biometric authentication.
- Token-based authentication.
- Multi-Factor Authentication (MFA).

**Example:** Logging into an account using a password and OTP.

**Purpose:** Prevents unauthorized users from accessing protected resources.

---

## 9. Kerberos

Kerberos is a network authentication protocol that uses secret-key cryptography and tickets to authenticate users and services over an insecure network.

It allows users to access network services without repeatedly sending passwords.

### Main Components

1. **Client:** User requesting a service.
2. **Authentication Server (AS):** Verifies the user's identity.
3. **Ticket Granting Server (TGS):** Issues service tickets.
4. **Service Server:** Provides the requested service.

The AS and TGS together form the Key Distribution Center (KDC).

### Kerberos Architecture

```
          Client
             |
             v
      +-------------+
      |     AS      |
      | Auth Server |
      +-------------+
             |
        TGT Issued
             |
             v
      +-------------+
      |     TGS     |
      | Ticket Grant|
      |   Server    |
      +-------------+
             |
      Service Ticket
             |
             v
      +-------------+
      |   Service   |
      |   Server    |
      +-------------+
```

### A. Authentication Server (AS)

- First point of contact in Kerberos authentication.
- Verifies the user's identity.
- Issues a Ticket Granting Ticket (TGT).
- Helps the client begin the authentication process.

### B. Ticket Granting Server (TGS)

- Issues tickets for specific network services.
- Receives and verifies the TGT.
- Provides a Service Ticket to the client.
- Avoids requiring the user to enter their password for every service.

### C. Ticket Granting Ticket (TGT)

- A ticket issued by the Authentication Server.
- Used to request service tickets from the TGS.
- Allows users to access multiple services without repeatedly authenticating with their password.

### D. Service Ticket

- Issued by the TGS.
- Used by the client to access a particular service.
- Proves that the client has been authenticated.

---

## 10. Kerberos Message Exchange

Kerberos authentication mainly involves three stages.

### Stage 1: Authentication Service Exchange

1. Client sends an authentication request to AS.
2. AS verifies the user.
3. AS sends a TGT and a client-TGS session key to the client.

### Stage 2: Ticket Granting Service Exchange

1. Client sends the TGT to TGS.
2. Client requests access to a particular service.
3. TGS verifies the request.
4. TGS sends a Service Ticket to the client.

### Stage 3: Client/Server Authentication

1. Client sends the Service Ticket to the service server.
2. Server verifies the ticket.
3. Server may authenticate itself to the client.
4. Secure communication begins.

### Complete Kerberos Diagram

```
       CLIENT             AS              TGS          SERVER
          |                |               |              |
          |-- AS Request ->|               |              |
          |                |               |              |
          |<- TGT ---------|               |              |
          |                |               |              |
          |---------------- TGS Request -->|              |
          |                |               |              |
          |<--------------- Service Ticket-|              |
          |                |               |              |
          |----------------------------------------------->|
          |             Service Request                    |
          |<-----------------------------------------------|
          |             Service Response                   |
```

### Advantages of Kerberos

- Provides secure user authentication.
- Uses encrypted tickets.
- Passwords are not repeatedly transmitted over the network.
- Supports mutual authentication.
- Allows single sign-on (SSO).

### Limitation

- Requires synchronized clocks.
- Depends on the availability and security of the KDC.

---

# Quick Revision Table

| Topic | Remember |
|---|---|
| Symmetric Key Distribution | Shares a common secret key. |
| Public Key Distribution | Shares public keys securely. |
| Public-Key Authority | Provides verified public keys. |
| Digital Certificate | Connects identity with a public key. |
| X.509 | Standard certificate format. |
| CA | Issues and manages certificates. |
| Certificate Revocation | Cancels invalid certificates. |
| User Authentication | Verifies user identity. |
| Kerberos | Ticket-based authentication protocol. |
| AS | Verifies users and issues TGT. |
| TGS | Issues service tickets. |
| TGT | Used to request service tickets. |
| Service Ticket | Allows access to a particular service. |

# Important Exam Points

- Learn the difference between Public-Key Authority and CA.
- Remember the fields of an X.509 certificate.
- Understand CRL and OCSP.
- Learn all four stages of public-key distribution.
- Focus on Kerberos architecture and its three-stage message exchange.
- Remember that AS and TGS together form the KDC.