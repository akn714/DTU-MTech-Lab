# IP Security (IP Sec)

### Authentication Header (AH)
- Video Explination: [YT Lecture](https://www.youtube.com/watch?v=baTcW5ofgFo&list=PLYwpaL_SFmcArHtWmbs_vXX6soTK3WEJw&index=44)

## 1. IPsec
IPsec (Internet Protocol Security) is a set of protocols
that provides secure communication over IP networks.
It provides encryption, authentication and data integrity.

## 2. Modes of IPsec

### Tunnel Mode
- Protects the entire original IP packet.
- Adds a new IP header.
- Commonly used in VPNs.
- Used for gateway-to-gateway communication.

### Transport Mode
- Protects only the IP payload.
- Original IP header remains unchanged.
- Has less overhead.
- Commonly used for host-to-host communication.

## 3. AH (Authentication Header)
- Provides authentication and data integrity.
- Protects against replay attacks.
- Does NOT provide encryption or confidentiality.
- IP protocol number: 51.

## 4. ESP (Encapsulating Security Payload)
- Provides encryption and confidentiality.
- Supports authentication and data integrity.
- Protects against replay attacks.
- Commonly used in VPNs.
- IP protocol number: 50.

### AH vs ESP
| Feature | AH | ESP |
|---|---|---|
| Encryption | No | Yes |
| Authentication | Yes | Optional |
| Integrity | Yes | Optional |
| Confidentiality | No | Yes |
| Replay protection | Yes | Yes |

## 5. AH and ESP in Different Modes
- AH Transport: Authenticates payload and selected
  IP header fields.
- AH Tunnel: Authenticates the entire original IP packet.
- ESP Transport: Encrypts and protects IP payload.
- ESP Tunnel: Encrypts and protects the entire
  original IP packet.

## 6. SA (Security Association)
- A one-way logical security agreement between devices.
- Defines how data is protected using IPsec.
- Contains SPI, encryption algorithm, authentication
  algorithm, keys, mode and lifetime.
- Two SAs are needed for two-way communication.

## 7. SAD (Security Association Database)
- Stores information about active SAs.
- Contains SPI, keys, algorithms, sequence numbers,
  mode and SA lifetime.

## 8. SPD (Security Policy Database)
- Stores security rules for IP packets.
- Decides how incoming and outgoing packets are handled.

### Three SPD Actions
1. Protect – Apply IPsec security.
2. Discard – Drop the packet.
3. Bypass – Allow packet without IPsec protection.

### SPD vs SAD
- SPD = Decides what security to apply.
- SAD = Stores how security is applied.

## 9. IKE (Internet Key Exchange)
- Used to establish and manage SAs.
- Exchanges cryptographic keys securely.
- Authenticates communicating devices.
- Negotiates security parameters.

### IKEv1 Phases

Phase 1:
- Authenticates both devices.
- Establishes a secure channel called IKE SA.
- Uses Main Mode or Aggressive Mode.

Phase 2:
- Establishes IPsec SAs.
- Negotiates security parameters for data protection.
- Uses Quick Mode.

Note: IKEv2 uses IKE_SA_INIT and IKE_AUTH exchanges.

## 10. Combining Security Associations
- Means using multiple SAs together.
- Also called an SA Bundle.
- Provides multiple security services.
- Example: Combining AH and ESP for authentication
  and encryption.

## 11. Key Management in IPsec
Responsible for generating, exchanging, distributing
and managing cryptographic keys.

### Functions
- Key generation.
- Secure key exchange.
- Device authentication.
- SA establishment.
- Key renewal and deletion.

### Types
1. Manual Key Management – Keys configured manually.
2. Automatic Key Management – Keys exchanged
   automatically using IKE.

## Quick Revision
- IPsec = Network-layer security.
- AH = Authentication + Integrity.
- ESP = Encryption + Optional Authentication.
- SA = One-way security agreement.
- SAD = Stores SA information.
- SPD = Stores security policies.
- IKE = Key exchange and SA management.
- Tunnel Mode = Protects entire original IP packet.
- Transport Mode = Protects IP payload.
- Key Management = Generates and manages keys.