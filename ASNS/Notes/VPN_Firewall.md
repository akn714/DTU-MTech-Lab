# Unit 11 – Additional Network Security Topics

## 1. VPN – Architecture, Working and Diagram

### What is VPN?
VPN stands for Virtual Private Network. It creates a secure, encrypted connection over a public network such as the Internet.

It allows users to access a private network securely from different locations.

**Example:** An employee working from home accesses their company's private network using a VPN.

### VPN Architecture

```
     Remote User
          |
          v
    +-------------+
    | VPN Client  |
    +-------------+
          |
          | Encrypted Tunnel
          |
      Internet
          |
          v
    +-------------+
    | VPN Server  |
    +-------------+
          |
          v
    +-------------+
    | Private LAN |
    +-------------+
```

### Working of VPN

1. User starts a VPN connection using a VPN client.
2. VPN client connects to the VPN server.
3. Authentication verifies the user's identity.
4. An encrypted tunnel is established.
5. Data is encrypted before being sent over the Internet.
6. VPN server decrypts the data and forwards it to the private network.

### Types of VPN
- **Remote Access VPN:** Connects individual users to a private network.
- **Site-to-Site VPN:** Connects two or more different networks securely.

### Advantages
- Provides data confidentiality.
- Protects communication over public networks.
- Allows secure remote access.
- Helps protect sensitive information.

---

## 2. Firewall Design Principles

### What is a Firewall?
A firewall is a network security system that monitors and controls incoming and outgoing network traffic based on predefined security rules.

It acts as a barrier between a trusted internal network and an untrusted external network.

### Firewall Diagram

```
     Internal Network
      (Trusted LAN)
           |
           |
      +----------+
      | FIREWALL |
      +----------+
           |
           |
       Internet
     (Untrusted)
```

### Main Design Principles

1. **All Traffic Must Pass Through Firewall:**
   - Every connection between internal and external networks should pass through the firewall.

2. **Only Authorized Traffic Is Allowed:**
   - Firewall permits traffic according to predefined security policies.

3. **Firewall Must Be Secure:**
   - The firewall itself should be protected from unauthorized access and attacks.

4. **Default Deny Policy:**
   - All traffic is blocked by default unless explicitly permitted.

5. **Logging and Monitoring:**
   - Firewall records network activities to detect suspicious behavior.

**Purpose:** Firewall design principles help prevent unauthorized access and protect internal networks.

---

## 3. Types of Firewalls

There are four commonly studied types of firewalls.

### A. Packet Filtering Firewall

- Examines individual network packets.
- Checks source IP, destination IP, port number, and protocol.
- Allows or blocks packets according to predefined rules.
- Works mainly at the Network and Transport layers.

**Example:** Blocking all incoming traffic from a particular IP address.

**Advantages:** Fast and simple.

**Disadvantages:** Cannot deeply inspect application data.

### B. Stateful Inspection Firewall

- Monitors the state of active network connections.
- Maintains a state table containing connection information.
- Allows packets that belong to valid, established connections.
- Provides better security than basic packet filtering.

**Example:** Allows response packets belonging to a connection initiated by an internal user.

**Advantages:** More secure than basic packet filtering.

**Disadvantages:** Requires more memory and processing power.

### C. Application-Level Gateway

Also called an Application Proxy Firewall.

- Works at the Application Layer.
- Acts as an intermediary between the client and server.
- Inspects application-level traffic.
- Can filter HTTP, FTP, and other application requests.

**Example:** A proxy firewall checks HTTP requests before allowing access to a website.

**Advantages:** Provides detailed application-level security.

**Disadvantages:** Slower because it performs deeper inspection.

### D. Circuit-Level Gateway

- Monitors TCP or UDP connection establishment.
- Checks whether a session is legitimate.
- Does not usually inspect the actual application data.
- Works mainly at the Session Layer conceptually.

**Example:** SOCKS proxy servers can operate as circuit-level gateways.

**Advantages:** Hides internal network details and has relatively low overhead.

**Disadvantages:** Cannot detect malicious content inside application data.

### Comparison of Firewalls

| Type | Main Function |
|---|---|
| Packet Filtering | Checks individual packets. |
| Stateful Inspection | Tracks active connections. |
| Application-Level Gateway | Inspects application data. |
| Circuit-Level Gateway | Checks connection establishment. |

---

## 4. Intrusion Detection System (IDS)

### What is IDS?
IDS stands for Intrusion Detection System.

It is a security system that monitors network traffic or computer activities to detect suspicious behavior, attacks, and unauthorized access.

Unlike a firewall, IDS mainly detects and alerts rather than automatically blocking traffic.

### IDS Architecture

```
       Network Traffic
             |
             v
      +--------------+
      | IDS Sensor   |
      +--------------+
             |
             v
      +--------------+
      | Analysis     |
      | Engine       |
      +--------------+
             |
             v
      +--------------+
      | Alert System |
      +--------------+
             |
             v
       Administrator
```

### Types of IDS

1. **Network-Based IDS (NIDS):**
   - Monitors traffic across a network.
   - Detects suspicious network activities.

2. **Host-Based IDS (HIDS):**
   - Monitors activities on an individual computer.
   - Checks system logs, files, and processes.

### Detection Methods

- **Signature-Based Detection:** Detects attacks by comparing activities with known attack patterns.
- **Anomaly-Based Detection:** Identifies unusual behavior compared with normal activity.

### Advantages
- Detects unauthorized activities.
- Monitors network security.
- Generates alerts about suspicious behavior.

---

## 5. Trusted Systems

### What is a Trusted System?
A Trusted System is a computer system designed to enforce security policies and prevent unauthorized access to data and resources.

It ensures that only authorized users can access sensitive information.

### Main Components

1. **Identification:** Identifies the user.
2. **Authentication:** Verifies the user's identity.
3. **Access Control:** Determines what resources a user can access.
4. **Auditing:** Records user activities for security monitoring.
5. **Reference Monitor:** Checks every access request against security rules.

### Important Concept – Reference Monitor

A reference monitor is a security mechanism that controls access between users and system resources.

It should have three properties:

- **Complete Mediation:** Checks every access request.
- **Tamperproof:** Cannot be modified by unauthorized users.
- **Verifiable:** Small enough to be tested and verified.

**Example:** An operating system that allows only authorized users to access confidential files.

---

## 6. SET (Secure Electronic Transaction)

### What is SET?
SET stands for Secure Electronic Transaction.

It is a security protocol developed by Visa and Mastercard to protect credit card transactions over the Internet.

Its main purpose is to provide secure online payment processing.

### Participants in SET

1. **Cardholder:** Customer making the purchase.
2. **Merchant:** Seller providing goods or services.
3. **Issuer:** Bank that issued the customer's card.
4. **Acquirer:** Merchant's bank.
5. **Payment Gateway:** Processes payment information.
6. **Certificate Authority (CA):** Issues digital certificates.

### Working of SET

1. Customer selects products from an online store.
2. Merchant sends a purchase request.
3. Customer sends order information and encrypted payment information.
4. Merchant verifies the customer's digital certificate.
5. Payment gateway verifies and processes payment details.
6. Bank authorizes or rejects the transaction.
7. Merchant receives confirmation and completes the order.

### SET Architecture

```
       Cardholder
           |
           v
        Merchant
           |
           v
     Payment Gateway
           |
           v
        Acquirer
           |
           v
      Card Network
           |
           v
         Issuer
```

### Important Features

- Uses encryption to protect payment information.
- Uses digital certificates for authentication.
- Uses digital signatures for integrity and authentication.
- Keeps payment information protected from unauthorized parties.

**Note:** SET was designed for secure card payments but is now largely obsolete and replaced by modern payment security technologies.

---

## 7. Electronic Money

### What is Electronic Money?
Electronic Money (E-Money) is a digital form of money used to make electronic payments instead of using physical cash.

It is stored and transferred electronically.

**Examples:**
- Digital wallets.
- Prepaid electronic cards.
- Stored-value payment systems.

### Types of Electronic Money

1. **Identified E-Money:**
   - The identity of the user is known.
   - Transactions can be associated with a particular user.

2. **Anonymous E-Money:**
   - User identity is not directly revealed during the payment.
   - Similar to cash in terms of privacy.

### Working

1. User deposits money into an electronic wallet or account.
2. Digital value is stored electronically.
3. User selects a product or service.
4. Payment is transferred electronically.
5. Merchant receives payment confirmation.

### Advantages
- Fast and convenient payments.
- Reduces the need for physical cash.
- Supports online transactions.
- Easy to transfer and manage.

### Disadvantages
- Risk of online fraud.
- Requires electronic devices or payment infrastructure.
- Technical failures can affect transactions.

---

## 8. WAP Security

### What is WAP?
WAP stands for Wireless Application Protocol.

It is a communication protocol designed to allow mobile devices to access Internet services over wireless networks.

WAP security protects information exchanged between mobile devices and web servers.

### WAP Architecture

```
       Mobile Device
             |
             v
       Wireless Network
             |
             v
        WAP Gateway
             |
             v
         Internet
             |
             v
         Web Server
```

### WAP Security Protocol – WTLS

WTLS stands for Wireless Transport Layer Security.

It is a security protocol designed for wireless communication in traditional WAP architectures.

### Main Security Services

1. **Confidentiality:** Encrypts data to prevent unauthorized reading.
2. **Integrity:** Detects modification of transmitted data.
3. **Authentication:** Verifies the identity of communicating parties.
4. **Secure Communication:** Protects information exchanged over wireless networks.

### Working

1. Mobile device connects to a WAP gateway.
2. WTLS establishes a secure connection over the wireless side.
3. Data is encrypted during wireless transmission.
4. Gateway processes and forwards requests to the Internet.
5. Server responds through the gateway.

### WAP Gap Problem

In traditional WAP 1.x systems, the gateway may decrypt data received over WTLS and then establish a separate TLS connection to the server.

This creates a security gap because data may be exposed at the gateway.

**Solution:** Use end-to-end security where possible, or modern secure protocols that protect data across the entire communication path.

---

## 9. Malware, Viruses and Worms

### A. Malware

Malware stands for Malicious Software.

It refers to any software designed to damage systems, steal information, or gain unauthorized access.

**Examples:** Viruses, worms, Trojans, ransomware, and spyware.

### Types of Malware

- **Virus:** Attaches itself to a legitimate file or program.
- **Worm:** Spreads automatically across networks without requiring a host file.
- **Trojan Horse:** Disguises itself as legitimate software to trick users.
- **Ransomware:** Locks or encrypts data and demands payment.
- **Spyware:** Secretly collects user information.

### B. Computer Virus

A computer virus is a malicious program that attaches itself to another program or file and spreads when the infected host is executed.

**Characteristics:**
- Requires a host file or program.
- Can modify or damage files.
- Spreads through infected files and removable media.

### C. Computer Worm

A worm is a standalone malicious program that can replicate and spread automatically across networks.

**Characteristics:**
- Does not require a host program.
- Spreads automatically.
- Can consume network bandwidth.
- May cause system slowdowns.

### Virus vs Worm

| Virus | Worm |
|---|---|
| Needs a host file or program. | Standalone program. |
| Usually spreads when an infected file runs. | Spreads automatically. |
| Often infects files. | Often spreads through networks. |
| May require user interaction. | Usually does not require user interaction to spread. |

### Protection Against Malware

- Install updated antivirus software.
- Avoid suspicious links and attachments.
- Keep operating systems updated.
- Download software from trusted sources.
- Maintain regular backups.

---

## 10. TSP (Time-Stamp Protocol)

### What is TSP?
TSP stands for Time-Stamp Protocol.

It is a protocol used to prove that a particular digital document or data existed at a specific point in time.

It is standardized in RFC 3161.

### Purpose

- Provides proof of the existence of data at a particular time.
- Helps verify when a digital document was created or signed.
- Supports digital signatures and electronic records.
- Helps prevent backdating of documents.

### Important Components

1. **Client:** Sends a timestamp request.
2. **Time-Stamping Authority (TSA):** Trusted authority that generates timestamps.
3. **Timestamp Token:** Digitally signed proof containing the timestamp and data hash.

### Working of TSP

1. Client creates a hash of the document.
2. Client sends the hash to the Time-Stamping Authority.
3. TSA records the current trusted time.
4. TSA creates a timestamp token containing the hash and time.
5. TSA digitally signs the token.
6. Client receives the token and stores it with the document.
7. Anyone can later verify the token using the TSA's public key.

### TSP Diagram

```
        Client
          |
          | Document Hash
          v
   +------------------+
   | Time-Stamping    |
   | Authority (TSA)  |
   +------------------+
          |
          | Add Trusted Time
          v
   +------------------+
   | Timestamp Token  |
   | Digital Signature|
   +------------------+
          |
          v
        Client
```

### Advantages
- Provides proof of document existence at a specific time.
- Helps verify digital signatures.
- Supports secure electronic transactions.
- Provides reliable time evidence.

---

## 11. SSL vs TSP Comparison

SSL and TSP are different security technologies used for different purposes.

| SSL | TSP |
|---|---|
| Secure Sockets Layer. | Time-Stamp Protocol. |
| Provides secure communication. | Provides proof of time. |
| Protects data during transmission. | Proves that data existed at a particular time. |
| Uses encryption and authentication. | Uses hashing and digital signatures. |
| Works between communicating parties. | Uses a trusted Time-Stamping Authority. |
| Used in older secure web communication. | Used for digital documents and signatures. |
| Successor is TLS. | Standardized as RFC 3161. |

### Example

- **SSL/TLS:** Protects your login information when accessing an HTTPS website.
- **TSP:** Proves that a digital contract existed at a particular date and time.

**Conclusion:** SSL/TLS protects communication, whereas TSP provides trusted evidence of when data existed.

---

# Quick Revision Table

| Topic | Remember |
|---|---|
| VPN | Creates an encrypted tunnel over a public network. |
| Firewall | Controls incoming and outgoing network traffic. |
| Packet Filtering | Checks individual packets. |
| Stateful Inspection | Tracks active connections. |
| Application Gateway | Inspects application-level traffic. |
| Circuit Gateway | Checks connection establishment. |
| IDS | Detects suspicious activities and generates alerts. |
| Trusted System | Enforces security policies and access control. |
| SET | Secures electronic card transactions. |
| Electronic Money | Digital form of money. |
| WAP Security | Protects wireless communication. |
| Malware | Software designed to cause harm. |
| Virus | Attaches to a host file or program. |
| Worm | Spreads independently across networks. |
| TSP | Provides proof of data existence at a specific time. |

# Important Exam Preparation Tips

Focus especially on these topics:

1. **VPN:** Learn architecture, working, and diagram.
2. **Firewalls:** Understand all four types and their differences.
3. **IDS:** Learn definition, types, and working diagram.
4. **SET:** Remember participants and transaction steps.
5. **WAP Security:** Understand WTLS and the WAP gap problem.
6. **Malware:** Clearly understand the difference between viruses and worms.
7. **TSP:** Learn TSA, timestamp token, and working diagram.
8. **SSL vs TSP:** Remember the purpose and main differences.