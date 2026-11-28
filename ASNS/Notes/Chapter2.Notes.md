## Conventional / Symmetric Encryption
- Same secret key is used by both parties.

### Algorithms
- DES
- AES
- IDEA

### Location of Encryption Devices
- Link Encryption
    - Encryption occurs between two directly connected network devices.
    - Each network link can be protected separately.
    ```
    A ──[Encrypt]── Network ──[Decrypt]── B
    ```
- End-to-End Encryption
    - Encryption happens at the endpoints.
    ```
    A
    ↓
    [Encrypt]
    ↓
    Network
    ↓
    [Decrypt]
    ↓
    B
    ```

### Cipher Block Modes
- ECB: Electronic Codebook
- CBC: Cipher Block Chaining
- CFB: Cipher Feedback
- OFB: Output Feedback
- CTR: Counter

#### ECB
- Every block is encrypted completely separately using the same key.
- Identical plaintext blocks produce identical ciphertext blocks.

$$ C_i = E_K(P_i) $$

#### CBC
- Each plaintext block is XORed with the previous ciphertext block before encryption.

$$ C_i = E_K(P_i \oplus C_{{i-1}}) $$

- where C₀ = IV.
- **Important:** CBC uses an IV (Initialization Vector).

#### CFB
- Turns a block cipher into something similar to a stream cipher.
- Previous ciphertext is fed back into the encryption function.
- The encryption output is XORed with the current plaintext to generate ciphertext.

$$ C_i = P_i \oplus E_K(C_{{i-1}}) $$

- where C₀ = IV.

#### OFB
- Similar to CFB, but the encryption output itself is fed back instead of the ciphertext.
- Generates a keystream independently of the plaintext and XORs it with plaintext.

$$ O_i = E_K(O_{{i-1}}) $$

$$ C_i = P_i \oplus O_i $$

- where O₀ = IV.

#### CTR
- A counter is encrypted and XORed with plaintext.
- Counter value is incremented for each block.
- Each block can be encrypted independently, allowing parallel encryption.

$$ O_i = E_K(\\text{{Counter}}_i) $$

$$ C_i = P_i \oplus O_i $$

- The same counter value must never be reused with the same key.

## Key Distribution
- **Manual/physical delivery** — a key is physically handed over (courier, secure channel) — secure but doesn't scale.
- **Third-party delivery** — a trusted party physically delivers the key to both ends.
- **Using an existing (older) key** — encrypt a new key using a previously established shared key and send it over the existing secure channel.
- **Using a Key Distribution Center (KDC)** — a trusted server shares a distinct secret key ("master key") with every party in advance; when two parties want to communicate, the KDC generates a one-time session key and securely distributes it to both, encrypted under their respective master keys. This is the scalable approach used in systems like Kerberos.

## Approaches to Message Authentication
- Symmetric Encryption
    - Sender encrypts the message using a shared secret key.
    - Only someone with the key should be able to produce the valid protected message.
- MAC
    - A Message Authentication Code is generated using:
    ```
    Message + Secret Key
            ↓
        MAC
    ```
    - Receiver calculates the MAC again.
    ```
    Received message
        +
    Secret key
        ↓
    Calculate MAC
        ↓
    Compare
    ```
    ![mac](./images/mac.png)
- Cryptographic Hash
    ```
    Message
    ↓
    Hash function
    ↓
    Hash value
    ```

## Secure Hash Function
- A hash function converts data of arbitrary size into a fixed-size value.
- Properties
    - 1. Fixed output: Different-size inputs produce fixed-size hash.
    - 2. Efficient: Hash should be quick to calculate.
    - 3. Preimage Resistance
    ```
    Given: Hash → ?
    It should be computationally infeasible to find the original message.
    ```
    - 4. Collision Resistance: It should be difficult to find any two different messages having the same hash.
- Video Explination: [YT Lecture](https://www.youtube.com/watch?v=RKp2gnrF_9c)

![sha1](images/sha1.png)
![sha-algo](images/sha_algo.png)

## SHA-512

### 1. Message Schedule
- Expands a 1024-bit message block into 80 words (W0 to W79), each 64 bits.
- First 16 words come directly from the message; remaining 64 are generated using:

    Wt = σ1(Wt-2) + Wt-7 + σ0(Wt-15) + Wt-16 (mod 2^64)

    σ0(x) = ROTR1(x) XOR ROTR8(x) XOR SHR7(x)

    σ1(x) = ROTR19(x) XOR ROTR61(x) XOR SHR6(x)

### 2. Initial Hash Values (IHV)
- 8 predefined constants, each 64 bits, used to initialize the hash state.
- These values are updated after processing each message block.

    H0 = 6a09e667f3bcc908
    H1 = bb67ae8584caa73b
    H2 = 3c6ef372fe94f82b
    H3 = a54ff53a5f1d36f1
    H4 = 510e527fade682d1
    H5 = 9b05688c2b3e6c1f
    H6 = 1f83d9abfb41bd6b
    H7 = 5be0cd19137e2179

### 3. Compression Function
- Core operation that processes each message block using 80 rounds.
- Uses 8 working variables (A-H), 80 scheduled words (Wt), and round constants (Kt) to update the hash state.
- Final updated hash values become the input state for the next block; after the last block, they form the message digest.


## HMAC
- HMAC = Hash-based Message Authentication Code
- It combines: `Hash Function + Secret Key`

Basic idea:
```
Message + Secret Key
        ↓
      HMAC
        ↓
 Authentication Tag
```
Receiver uses the same secret key and calculates HMAC again.


$$ HMAC(K,M) = H((K' \oplus opad)\ ||\ H((K' \oplus ipad)\ ||\ M)) $$
```
K → secret key
M → message
ipad → inner padding
opad → outer padding
```
- Video Explination: [YT Lecture 1](https://www.youtube.com/watch?v=vdzB5Rraeb4), [YT Lecture 2](https://www.youtube.com/watch?v=sxWxCtJ3og0&t=52s)

