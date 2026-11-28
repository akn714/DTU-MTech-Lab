# Modern Block Ciphers
- Modern Block Cipher Principles:
    - **Confusion:** Hides the relationship between the key and ciphertext.
    - **Diffusion:** Spreads the influence of each plaintext bit across many ciphertext bits.
    - **Substitution:** Replaces input bits with different values.
    - **Permutation:** Rearranges bits to increase security.
    - **Multiple Rounds:** Repeats operations to strengthen encryption.
    - **Key Mixing:** Combines the secret key with data during encryption.

- Important design goals:
    - Confusion
    - Diffusion
    - Large key space
    - Avalanche effect
    - Resistance to cryptanalysis

### Shannon's Confusion and Diffusion
#### Confusion (doing substitution)
- Makes the relationship between the key and the ciphertext as complex/obscure as possible, so that even if an attacker has some statistical information about the ciphertext, they can't easily deduce the key.
- Achieved primarily through substitution (e.g., S-boxes).

#### Diffusion (doing permutation/transposition)
- Spreads the statistical structure of the plaintext across the ciphertext, so that changing a single plaintext bit changes many ciphertext bits (and vice versa), hiding redundancy/patterns in the plaintext.
- Achieved primarily through permutation/transposition.

> Modern block ciphers combine many rounds of substitution (confusion) and permutation (diffusion) to build strong overall security from simple building blocks.

### Feistel Structure
A generic design used by many block ciphers (including DES). Each block is split into two halves, L and R. In each round:

$$ L_i = R_{i-1} $$ $$ R_i = L_{i-1} \oplus F(R_{i-1},K_i) $$

Where:
- L = left half
- R = right half
- Kᵢ = round key
- F = round function

![feistel structure](images/feistel_structure.png)


### DES: Data Encryption Standard
- Best explination of DES in this [article](https://medium.com/@ahsanbarkati/the-des-data-encryption-standard-16466b45c30d).
- [Youtube Video](https://www.youtube.com/watch?v=bqDkLhHjGXE)

| Property      | DES         |
| ------------- | ----------- |
| Block size    | **64 bits** |
| Key           | **64 bits** |
| Effective key | **56 bits** |
| Rounds        | **16**      |
| Structure     | **Feistel** |

#### DES Encryption
1. Initial Permutation (IP): Rearranges 64-bit plaintext.
2. Split: Divides data into two 32-bit halves (L and R).
3. 16 Rounds: Each round performs:
   - Expansion (E-Box): 32 → 48 bits.
   - XOR with 48-bit round key.
   - S-Box: 48 → 32 bits.
   - P-Box: Rearranges the 32 bits.
4. Swap: Exchanges left and right halves.
5. Final Permutation (FP): Produces 64-bit ciphertext.

#### Key Generation
```text
64-bit original key
       ↓
     PC-1
       ↓
56-bit key
       ↓
Split into C0 and D0 (28 bits each)
       ↓
Left shifts
       ↓
     PC-2
       ↓
48-bit Round Key
```
![key generation in DES](images/key_generation_in_DES.png)


PC-1: Permuted Choice 1; removes 8 parity bits (64 → 56 bits).

PC-2: Permuted Choice 2; compression permutation (56 → 48 bits).

E-Box: Expands data from 32 → 48 bits.

P-Box: Rearranges 32 bits after S-Box substitution.

DES generates 16 round keys, each 48 bits.

#### Modern Block Cipher Principles
- Confusion: Hides the relationship between key and ciphertext.
- Diffusion: Spreads the influence of plaintext bits across ciphertext.
- Substitution: Replaces bits with different values.
- Permutation: Rearranges bits.
- Multiple rounds: Strengthen encryption.
- Key mixing: Combines the secret key with data.

#### Strengths of DES
- Simple and easy to implement.
- Fast in hardware.
- Provides confusion and diffusion.
- Uses 16 rounds.

#### Weaknesses of DES
- 56-bit effective key is vulnerable to brute-force attacks.
- Small 64-bit block size.
- Vulnerable to cryptanalysis.
- Outdated and insecure today.

#### Double DES (2DES)
- Applies DES encryption twice using two keys.
- Nominal key length: 112 bits.
- Vulnerable to Meet-in-the-Middle attack.

**Formula:**

C = E(K2, E(K1, P))

#### Triple DES (3DES)
- Applies DES three times.
- Uses two or three keys.
- Common EDE sequence: Encrypt → Decrypt → Encrypt.
- More secure than DES, but slower.

**Formula:**

C = E(K3, D(K2, E(K1, P)))

#### Quick Comparison

| Feature | DES | Double DES | Triple DES |
| --- | --- | --- | --- |
| DES operations | 1 | 2 | 3 |
| Keys | 1 | 2 | 2 or 3 |
| Security | Low | Vulnerable to MITM | Higher |
| Speed | Fast | Slower | Slowest |

#### Exam Points:
- PC-1 and PC-2 are used in key generation.
- E-Box and P-Box operate on data.
- Double DES is vulnerable to Meet-in-the-Middle attacks.
- 3DES uses EDE.
- AES is preferred over DES and 3DES today.
