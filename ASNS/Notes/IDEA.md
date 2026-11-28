# IDEA Algorithm
- Video Explination: [YT Lecture](https://www.youtube.com/watch?v=iOE_3GW0njg)
## 1. Introduction and Working of IDEA

- IDEA stands for International Data Encryption Algorithm.
- It is a symmetric-key block cipher.
- Uses the same secret key for encryption and decryption.
- Converts plaintext into ciphertext using mathematical operations.
- It consists of 8 rounds + 1 final transformation.

## 2. Block Size and Key Size

- Block size: 64 bits.
- Key size: 128 bits.
- Subkey size: 16 bits.
- Total subkeys: 52.

## 3. Key Generation

- Takes a 128-bit original key.
- Divides it into eight 16-bit subkeys.
- Performs a circular left shift of 25 bits.
- Repeats the process to generate all 52 subkeys.

**Formula:**

New Key = Left Circular Shift (Original Key, 25 bits)

## 4. Eight Rounds

IDEA performs 8 rounds of encryption.

Each round uses:

- 6 subkeys.
- Addition modulo 2¹⁶.
- Multiplication modulo 2¹⁶ + 1.
- XOR operation.

After 8 rounds, a final transformation uses 4 subkeys.

## 5. Subkey Distribution

- Total subkeys = 52.
- Each of the 8 rounds uses 6 subkeys.

8 × 6 = 48 subkeys

Final transformation uses 4 subkeys.

48 + 4 = 52 subkeys

## 6. Mathematical Operations

### 1. Addition modulo 2¹⁶

X + Y (mod 65536)

### 2. Multiplication modulo 2¹⁶ + 1

X × Y (mod 65537)

**Special rule:** 0000 represents 65536 during multiplication.

### 3. XOR (Exclusive OR)

- 0 XOR 0 = 0
- 0 XOR 1 = 1
- 1 XOR 0 = 1
- 1 XOR 1 = 0

## 7. Encryption and Decryption

### Encryption:

- Takes 64-bit plaintext.
- Divides it into four 16-bit blocks.
- Applies 8 rounds using 48 subkeys.
- Performs final transformation using 4 subkeys.
- Produces 64-bit ciphertext.

Plaintext → IDEA → Ciphertext

### Decryption:

- Takes ciphertext as input.
- Uses inverse subkeys in reverse order.
- Applies inverse mathematical operations.
- Recovers the original plaintext.

Ciphertext → IDEA → Plaintext

## 8. Strengths of IDEA

- Uses a strong 128-bit key.
- Provides good resistance to brute-force attacks.
- Uses three different mathematical operations.
- Provides confusion and diffusion.
- Supports both encryption and decryption.
- Can be implemented in software and hardware.

## Important formulas to remember:

- Addition: Modulo 65536
- Multiplication: Modulo 65537
- Key generation: Left circular shift by 25 bits
- Total subkeys: 52
- Rounds: 8 + 1 final transformation