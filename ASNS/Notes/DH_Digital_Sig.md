# Unit 6 – Diffie-Hellman and Digital Signatures

## 1. Diffie-Hellman Key Exchange

Diffie-Hellman is a cryptographic method that allows two users to generate the same shared secret key over an insecure network without directly exchanging the key.

### Working

1. Both users agree on two public numbers: a prime number (p) and a primitive root (g).
2. Alice selects a private key (a).
3. Bob selects a private key (b).
4. Both calculate their public values.
5. They exchange public values and calculate the same shared secret key.

### Formula

- Alice's public value: A = g^a mod p
- Bob's public value: B = g^b mod p
- Shared secret: K = B^a mod p = A^b mod p

### Diagram

```
       Alice                         Bob
         |                            |
   Private key (a)              Private key (b)
         |                            |
   A = g^a mod p               B = g^b mod p
         |                            |
         |------ Exchange A, B ------>|
         |                            |
   K = B^a mod p              K = A^b mod p
         |                            |
         |                            |
       Same Shared Secret Key
```

**Example:** Both users can generate the same secret key without sending that secret key over the network.

---

## 2. Primitive Roots

A primitive root is a number whose powers modulo a prime number produce all possible non-zero remainders.

### Example

Let p = 7 and g = 3.

```
3^1 mod 7 = 3
3^2 mod 7 = 2
3^3 mod 7 = 6
3^4 mod 7 = 4
3^5 mod 7 = 5
3^6 mod 7 = 1
```

The results are 3, 2, 6, 4, 5, 1.

Since all non-zero remainders are generated, 3 is a primitive root of 7.

**Use:** Primitive roots are used in Diffie-Hellman key exchange.

---

## 3. Public Values

Public values are numbers exchanged openly between two users during Diffie-Hellman key exchange.

- Prime number (p) and primitive root (g) are publicly known.
- Alice calculates A = g^a mod p.
- Bob calculates B = g^b mod p.
- Both exchange A and B over the network.
- Private keys (a and b) are never shared.

**Important:** Knowing public values should not make it practically possible to calculate the private keys when secure parameters are used.

---

## 4. Shared Secret Key Generation

A shared secret key is a common key independently calculated by two users.

### Steps

1. Alice calculates A = g^a mod p.
2. Bob calculates B = g^b mod p.
3. They exchange their public values.
4. Alice calculates K = B^a mod p.
5. Bob calculates K = A^b mod p.
6. Both obtain the same shared secret key.

### Formula

K = g^(ab) mod p

**Use:** The shared key can be used to generate symmetric encryption keys for secure communication.

---

## 5. Man-in-the-Middle Attack

A Man-in-the-Middle (MITM) attack occurs when an attacker secretly intercepts and possibly modifies communication between two parties.

### Working

1. Alice sends her public value to Bob.
2. Attacker intercepts the value and sends their own public value to Bob.
3. Bob's public value is also intercepted.
4. Attacker establishes separate shared keys with Alice and Bob.
5. Attacker can intercept and modify messages between them.

### Diagram

```
       Alice  <---->  Attacker  <---->  Bob
         |                |              |
         |                |              |
     Secret Key 1     Intercepts     Secret Key 2
                      Messages
```

### Prevention

- Use digital certificates.
- Authenticate communicating parties.
- Use digital signatures.
- Verify public keys before exchanging them.

**Important:** Basic Diffie-Hellman does not provide authentication, so it is vulnerable to MITM attacks.

---

## 6. Digital Signatures

A digital signature is a cryptographic technique used to verify the authenticity and integrity of digital messages or documents.

It is created using the sender's private key and verified using the sender's public key.

### Working

1. Sender creates a hash of the message.
2. Sender signs the hash using their private key.
3. Message and digital signature are sent to the receiver.
4. Receiver verifies the signature using the sender's public key.
5. If verification succeeds, the signature is valid.

### Diagram

```
       SENDER
          |
      Original Message
          |
       Hashing
          |
      Message Hash
          |
    Sign with Private Key
          |
    Digital Signature
          |
          v
       RECEIVER
          |
    Verify with Public Key
          |
    Signature Verification
```

### Advantages
- Verifies sender identity.
- Detects message modification.
- Provides non-repudiation.

---

## 7. Authentication

Authentication is the process of verifying the identity of a user or sender.

In digital signatures, authentication is achieved by verifying the signature using the sender's public key.

**Example:** Verifying that a digitally signed document was signed by the claimed sender.

---

## 8. Integrity

Integrity ensures that data is not changed or modified without authorization.

Digital signatures use hash functions to detect changes.

**Example:** If even one character of a signed document changes, signature verification will fail.

---

## 9. Non-Repudiation

Non-repudiation ensures that a sender cannot easily deny signing or sending a particular message.

Digital signatures provide evidence that the corresponding private key was used to sign the message.

**Example:** A person cannot easily deny signing a digitally signed electronic contract.

**Note:** Non-repudiation also depends on secure private-key management and reliable identity verification.

---

## 10. RSA Digital Signature

RSA is a public-key cryptographic algorithm that can be used for digital signatures.

It uses two keys:
- Private Key: Used for signing.
- Public Key: Used for verification.

### Working

1. Sender creates a hash of the message.
2. Sender signs the hash using the RSA private key.
3. Receiver receives the message and signature.
4. Receiver verifies the signature using the RSA public key.
5. Receiver checks whether the signature matches the message hash.

### Diagram

```
        Sender
           |
      Create Message
           |
         Hash
           |
    RSA Private Key
           |
     Digital Signature
           |
           v
        Receiver
           |
    RSA Public Key
           |
      Verification
           |
     Valid / Invalid
```

### Important Points

- Provides authentication.
- Ensures integrity.
- Supports non-repudiation.
- Uses public and private keys.

**Note:** Modern RSA signatures use secure padding schemes such as RSA-PSS rather than textbook RSA.

---

## 11. DSS (Digital Signature Standard)

DSS stands for Digital Signature Standard.

It is a standard developed by NIST for generating and verifying digital signatures.

The Digital Signature Algorithm (DSA) is one of the algorithms specified in DSS.

### Working

1. Sender creates a hash of the message.
2. DSA uses the sender's private key to generate a digital signature.
3. Message and signature are sent to the receiver.
4. Receiver uses the sender's public key to verify the signature.
5. Verification confirms the signature's validity.

### Important Features

- Provides authentication.
- Ensures message integrity.
- Supports non-repudiation.
- Uses public-key cryptography.
- Designed specifically for digital signatures, not encryption.

### RSA vs DSS

| RSA Signature | DSS (DSA) |
|---|---|
| Based on RSA algorithm. | Includes DSA algorithm. |
| Can be used for encryption and signatures. | Designed for digital signatures. |
| Uses RSA public and private keys. | Uses DSA public and private keys. |
| Supports digital signatures. | Supports digital signatures. |

---

# Quick Revision

| Topic | Remember |
|---|---|
| Diffie-Hellman | Generates a shared secret key. |
| Primitive Roots | Generate all non-zero remainders modulo p. |
| Public Values | Values exchanged openly. |
| Shared Secret | Common key calculated by both users. |
| MITM Attack | Attacker intercepts communication. |
| Digital Signature | Verifies a message or document. |
| Authentication | Confirms identity. |
| Integrity | Detects data modification. |
| Non-Repudiation | Prevents denial of signing. |
| RSA Signature | Uses RSA private and public keys. |
| DSS | Standard for digital signatures. |

**Important formulas to remember:**

- Alice's public key: A = g^a mod p
- Bob's public key: B = g^b mod p
- Shared secret: K = g^(ab) mod p