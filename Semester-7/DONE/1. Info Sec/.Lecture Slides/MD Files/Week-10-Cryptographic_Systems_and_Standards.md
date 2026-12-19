# Week-10-Cryptographic_Systems_and_Standards.pdf

## Page 1
From Primitives to Protocols: Cryptographic Systems, Standards & Cipher Suites
Mapping choices to Confidentiality, Integrity, Authentication, and Non- repudiation

## Page 2
Books
- Katz & Lindell, Introduction to Modern Cryptography (3e).- Ferguson, Schneier, Kohno, Cryptography Engineering.- Paar & Pelzl, Understanding Cryptography.- Aumasson, Serious Cryptography.- Anderson, Security Engineering (3e).- Stallings & Brown, Computer Security: Principles and Practice (Pearson).
## Standards / Specs
- RFC 8446 (TLS 1.3), RFC 5869 (HKDF), NIST SP 800-38D (AES-GCM).- Signal Protocol: X3DH & Double Ratchet (whitepapers).

## Page 3
By the end of this lecture you will be able to:
- Define a cryptographic system and its lifecycle stages (negotiation, authentication, keying, data protection, teardown).
- Read and reason about a cipher suite (e.g., TLS_AES_128_GCM_SHA256) and predict security properties.
- Map design choices to CIA + Auth + Non-repudiation.
- Compare variations: AES-GCM (AEAD) vs. CBC+HMAC, static DH vs. ephemeral DHE, PSK vs. certificates, forward secrecy.
- Apply PKI checks: chain, validity, revocation (CRL/OCSP) in the authentication stage.

## Page 4
Operational definition: A packaged set of cryptographic countermeasures that protects an end- to- end dialogue.  Examples: TLS, SSH, IPsec, QUIC.
Includes: negotiation, authentication, key establishment, message protection (communication), teardown.
## Goal:
Confidentiality (symmetric ciphers and key management),  - Integrity (MACs / AEAD tags; hashes feed MACs/KDFs),  - Authentication (certificates/PSK/handshake proofs),  - Non- repudiation (digital signatures + policy/logs).

## Page 5
1) Negotiation (protocol version, cipher suite)
2) Authentication (supplicant, verifier, credentials)
3) Keying (DH / ephemeral DHE; session-key derivation)
4) Data protection (AEAD or Encrypt+MAC for C & I)
5) Teardown (rekey/close, session lifetime)
## Threats addressed
MITM, replay, downgrade, key compromise, impersonation. Mitigations land in different stages; map them explicitly.

## Page 6
Cryptographic Systems: Handshaking Stages

[Image Description: A timeline diagram showing the handshake process between a Client PC (left) and Server (right). The stages are:
1. Stage 1: Negotiation (Cipher Suite) - represented by a padlock icon with a dial.
2. Stage 2: Authentication - showing a Supplicant (laptop) sending Credentials to a Verifier (server rack).
3. Stage 3: Keying - showing two users exchanging keys/locks.
4. Stage 4: Ongoing Communication - showing an Electronic Signature (a document with a pen).]

## Page 7
1. Negotiation Stage
## Cipher Suite Options
A cipher suite is a specific set of security methods and options for a cryptographic system (e.g., SSL/TLS).

| Cipher Suite | Key Negotiation | Digital Signature Method | Symmetric Key Encryption Method | Hashing Method for HMAC | Strength |
|---|---|---|---|---|---|
| NULL_WITH_NULL_NULL | None | None | None | None | None |
| RSA_EXPORT_WITH_RC4_40_MD5 | RSA export strength (40 bits) | RSA export strength (40 bits) | RC4 (40-bit key) | MD5 | Weak |
| RSA_WITH_DES_CBC_SHA | RSA | RSA | DES_CBC | SHA-1 | Stronger but not very strong |
| DH_DSS_WITH_3DES_EDE_CBC_SHA | Diffie-Hellman | Digital signature standard | 3DES_EDE_CBC | SHA-1 | Strong |
| RSA_WITH_AES_256_CBC_SHA256 | RSA | RSA | AES 256 bits | SHA-256 | Very strong |

## Page 8
Example: TLS 1.3: Cipher suite anatomy
Example: TLS_AES_128_GCM_SHA256
- AES_128_GCM \(\Rightarrow\) symmetric AEAD (confidentiality + integrity tag).- SHA256 \(\Rightarrow\) hash/HKDF for key schedule & transcript auth.- Key exchange/auth are negotiated separately in TLS 1.3 (e.g., an ephemeral-DH group + a certificate).
TLS 1.2- style: TLS_DHE_RSA_WITH_AES_256_GCM_SHA384
- DHE = ephemeral Diffie-Hellman (forward secrecy).- RSA = server authentication method (certificate with RSA key).
Note: Read a suite left- to- right: KEX/auth | symmetric mode | hash/MAC.
(ECDHE is the elliptic- curve version of DHE, same idea, smaller keys, but elliptic curves are outside our syllabus.)

## Page 9
Example: Signal Protocol: WhatsApp

| Stage | Mechanism (Signal) | Properties |
|---|---|---|
| Negotiation | Fetch peer pre-key bundle; app-fixed params (no weak-suite menu) | Strong defaults; downgrade re-sistance by design |
| Authentication | Signed prekeys + out-of-band safety-number check | Peer Auth, handshake I; deni-able (no NR) |
| Keying | X3DH/PQXDH → HKDF root key | FS; hybrid adds PQ-FS; seeds ratchets |
| Ongoing communication | Double Ratchet: per-message rekeying (per-message keys) | C, I, channel auth (tag); FS; de-niable |

C=Confidentiality, I=Integrity, Auth=Authentication, NR=Non-repudiation, FS=Forward Secrecy.

## Page 10
2. Authentication Stage: the problem
A Supplicant (client) must convince a Verifier (server), or vice versa, of who it is, over an open channel where anyone can claim any identity.
## Goal
The verifier gains confidence that the peer truly controls the claimed identity, and the exchange resists impersonation, replay, and MITM, ideally without exposing long- term secrets.

[Image Description: A diagram showing a Supplicant (laptop) sending "Credentials" (proofs of identity like passwords, etc.) to a Verifier (server). The Verifier tests the credentials, accepts or rejects the supplicant.]

We build up to a working scheme one step at a time, each step fixing the previous step's weakness.

## Page 11
The supplicant sends its password / shared secret and the verifier compares it.
## Why this fails
An eavesdropper on the wire simply reads the secret. It is replayable: capture it once, reuse it forever. The verifier must store every user's secret.
Next idea: prove knowledge of the secret without ever sending it.

## Page 12
The verifier sends a fresh random nonce; the supplicant replies with Hash(secret, nonce).
The secret never crosses the wire, and a fresh nonce blocks replay.
(This is how MS- CHAP works.)

[Image Description: A sequence diagram showing Challenge-Response authentication. 
1. Verifier creates a challenge message and sends it to the Supplicant.
2. Supplicant creates a response message: hashes the password with the challenge.
3. Supplicant sends response to Verifier.
4. Verifier hashes the expected password with the challenge to get the expected response.
5. Verifier compares the received response with the expected response.
Notes say "only hashing is involved, no encryption".]

## Page 13
Solution 2: the replay it must prevent, and its limit

[Image Description: A diagram showing a valid authentication session vs. a replay attack. 
Valid: Utility sends Identity, receives Nonce, sends Hash(Password, Nonce). 
Replay Attack: Impostor replays the Nonce from a valid session, gets an ignore response, and tries to replay Hash(Password, Nonce).]

A fresh nonce is essential: reuse one and the captured response replays.
## Deeper problem
Still a shared secret: both sides must pre- share it, so it cannot authenticate a server you have never met, and the verifier must store secrets. It proves "knows a shared secret," not a bound public identity.

## Page 14
Solution 3: prove you hold a private key, digital signatures
Give each party a key pair. Prove identity by signing a fresh challenge with the private key; the verifier checks it with the matching public key. No shared secret, the verifier needs only the public key.
Provides authentication of origin, integrity, and non- repudiation. Hash- then- sign: sign \(h = \mathrm{Hash}(M)\) (hashing mechanics come in the Communication stage). In the wild: RSA- PSS, ECDSA, Ed25519.

## Page 15
14/39

## Page 16
Which public key is really theirs? An attacker can present their own public key while claiming to be google.com. The signature check passes, but against the wrong key. We still need to bind a key to an identity.
This is exactly the question the digital certificate answers next.

## Page 17
Solution 4: bind identity to key, the digital certificate
An X.509 certificate is a signed statement that says "this public key belongs to this identity." Fields: Subject, Subject Public Key, Issuer, Validity window, Key Usage, SAN.
## Who signs it?
If the owner signs their own certificate (self- signed), we are back to "I vouch for me." We need a party both sides already trust.

## Page 18
Solution 5: a trusted signer, CA and PKI
A Certificate Authority (CA) (e.g., DigiCert) signs the certificate. The verifier trusts the CA's pre- installed public key and builds a chain up to a trusted root.
## Remaining operational checks:
Chain to a trusted root CA. Validity window (NotBefore/NotAfter). Revocation (CRL / OCSP) if a key is compromised early.
(PSK / token proofs are an alternative trust model, pre- shared, no CA.)

[Image Description: A diagram showing the CA PKI flow. 
1. Digital Signature to be tested with the public key of the true party.
2. Digital Certificate (public key of true party).
3. Certificate Authority (Verifier must know CA's public key to test whether the digital certificate has been altered).
4. If the public key of the true party verifies the digital signature, accept the supplicant.]

## Page 19
The ladder in one real certificate: google.com
Now every field means something: Subject, Issuer (the CA), validity window, public key, and the chain to a trusted root.

## Page 20
3. Keying Stage: agreement & session keys
Diffie- Hellman: fresh shared secret per session; derive symmetric keys via a KDF. Use ephemeral exponents (DHE) for forward secrecy. RSA key transport (legacy): no forward secrecy; deprecated in modern TLS.

## Page 21
The eavesdropper sees \(p, g, g^x, g^y\) but cannot form the shared key \(g^{xy}\) (discrete- log is hard).

[Image Description: A diagram of the Diffie-Hellman key exchange between Party X and Party Y. 
1. Exchange keying information: Agree on Diffie-Hellman group p (prime) and g (generator). Exchange is in the clear.
2. Party X generates random number x.
3. Party X computes x' = g^x mod p.
4. Exchange x' and y' in the clear.
5. Party X computes key = y'^x mod p = g^(xy) mod p.
(Same steps happen on Party Y side with y, y'=g^y mod p).
6. Subsequent encryption with symmetric session key g^(xy) mod p.
Note: An eavesdropper intercepting the keying information will still not know x or y and so will not be able to compute the symmetric session key g^xy mod p.]

## Page 22
Keying variation: Ephemeral Diffie- Hellman (DHE)
Static DH: the parties reuse the same secret exponents across sessions. If that long- term secret ever leaks, every past and future session key is exposed.
Ephemeral DH (DHE): pick a fresh random exponent every session \((a,b)\) , exchange \(g^{a}, g^{b}\) , derive the key, then erase \(a, b\) .
- The certificate's long-term key only signs the ephemeral \(g^{a}\) (authentication), it does not build the key.
- Forward secrecy (FS): stealing the long-term key later cannot recover past keys, the exponents that made them no longer exist.
Independent keys, compromising one leaks nothing about the others.

## Page 23
Public parameters (agreed in the clear): prime \(p = 23\) , generator \(g = 5\) .

| | Session 1 | Session 2 |
|---|---|---|
| Alice's fresh secret | a1 = 6 | a2 = 9 |
| Bob's fresh secret | b1 = 15 | b2 = 3 |
| Alice sends g^a mod 23 | 5^6 = 8 | 5^9 = 11 |
| Bob sends g^b mod 23 | 5^15 = 19 | 5^3 = 10 |
| Shared key g^ab mod 23 | 5^90 = 2 | 5^27 = 20 |

Same parties, same \(p, g\) , yet different session keys (2 vs 20), because the exponents are fresh and discarded after each handshake. If an attacker steals a long- term key tomorrow, Session 1's key (2) stays safe: \(a_1, b_1\) are already gone. That is forward secrecy.

## Page 24
4. Message by Message protection (Communication Stage)
Message- by- message authentication helps against: MITM (with auth), replay (with nonces/seqnos).
## Symmetric:
- AES/DES- Provides Confidentiality- Fast
## Asymmetric:
- RSA- Provides Confidentiality- Slow
What about integrity of each message?

## Page 25
A hash function H accepts a variable- length block of data M as input and produces a fixed- size result h = H(M), referred to as a hash value or a hash code

[Image Description: A diagram showing a hash function as a meat grinder. A variable-length message M (with padding P, L) goes in, a fixed-length hash value h comes out. Note: P, L = padding plus length field.]

The figure depicts the general operation of a cryptographic hash function.
Typically, the input is padded out to an integer multiple of some fixed length (e.g., 1024 bits), and the padding includes the value of the length of the original message in bits.

## Page 26
Message Authentication
Message Authentication- Message authentication is a mechanism or service used to verify the integrity of a message.- Message authentication assures that data received are exactly as sent (i.e., there is no modification, insertion, deletion, or replay).- In many cases, there is a requirement that the authentication mechanism assures that the purported identity of the sender is valid.- When a hash function is used to provide message authentication, the hash function value is often referred to as a message digest
- MD5 (now considered broken) (128 bit hash values)- SHA1 (broken, too) (160 bit hash values)- SHA2 family: SHA224, SHA256, SHA384, SHA512- SHA3 family: SHA3-224, SHA3-256, SHA3-384, SHA3-512

## Page 27
Message + hash, encrypted: variant (a)

[Image Description: Diagram showing Source A sending M and H(M) concatenated, then encrypted with key K. Destination B decrypts with K, extracts M, computes H(M) and compares it with the received hash. Formula: E(K, [M || H(M)]).]

Encrypt the whole thing: \(E(K, [M \parallel H(M)])\) with a shared key.
Provides: integrity and sender authentication (only A and B hold \(K\) ), and confidentiality (all of it is encrypted).
Still a problem: you pay to encrypt the whole message even when it is not secret.

## Page 28
Encrypt only the hash: variant (b)

[Image Description: Diagram showing Source A sending M in clear, and sending E(K, H(M)) encrypted. Destination B receives M, computes H(M), and compares it with decrypted E(K, H(M)).]

Send \(M\) in the clear with \(E(K, H(M))\) .
Provides: integrity and authentication with less work, since only the small hash is encrypted.
Still a problem: no confidentiality of \(M\) , and it still needs a shared key.

## Page 29
No encryption at all: variant (c)

[Image Description: Diagram showing Source A sending M in clear, and sending H(M || S) where S is a shared secret. Destination B receives M, computes H(M || S) and compares it.]

Share a secret \(S\) ; send \(M\) with \(H(M \| S)\) . Because \(S\) is never sent, an attacker cannot forge the tag.
Provides: integrity and authentication with no cipher at all.
Still a problem: no confidentiality, and naive \(H(M \| S)\) is open to length- extension. This is what HMAC fixes next.

## Page 30
Add confidentiality back: variant (d)

[Image Description: Diagram showing Source A sending E(K, [M || H(M || S)]) encrypted. Destination B decrypts to get M, computes H(M || S) and compares.]

Take variant (c) and encrypt everything: \(E(K,[M \| H(M \| S)]).\)
Provides: confidentiality, integrity, and authentication together.
Cost: back to needing both a cipher and a shared secret. Modern AEAD (AES- GCM) delivers all of this in one clean step.

## Page 31
HMAc for Message- by- Message Authentication

## Page 32
| Attack | Defense (stage) |
|---|---|
| MITM | Authenticated handshake (cert/PSK), transcript hashes, finished MAC. |
| Replay | Nonces, sequence numbers, unique session keys. |
| Downgrade | Version/cipher suite negotiation covered by transcript hash; servers disable weak suites. |

## Page 33
1
AEAD (e.g., AES- GCM, ChaCha20- Poly1305):
One construction for confidentiality and integrity (auth tag). Supports Associated Data (AAD): data that is authenticated but not encrypted, e.g., a TLS record header (version, type, length), a packet sequence number, or source and destination addresses, so routers can read them while any tampering is still detected.
## CBC+HMAC (older suites):
Separate cipher and HMAC; more config pitfalls (padding oracles, ordering).
Modern protocols prefer AEAD; integrity isn't optional.

## Page 34
AES- GCM = AES in Counter (CTR) mode (confidentiality) + GHASH (integrity), in one pass, giving a ciphertext C and a 128- bit authentication tag T.
## Inputs
Key K (128/256- bit) Unique nonce/IV N (96- bit) Plaintext P AAD: associated data, authenticated but not encrypted (e.g., headers)
Verify (decrypt): recompute \(T^{\prime}\) over \((N,\mathrm{AAD},C)\) ; if \(T^{\prime}\neq T\) , reject, no plaintext is released.

[Image Description: A block diagram of AES-GCM. Plaintext P goes into "AES-CTR_K (nonce N)" producing C. C and AAD go into "GHASH_H", producing tag T.]

## Page 35
A cipher is deterministic: the same key and plaintext give the same ciphertext. A nonce or IV breaks that so patterns do not leak.
- IV (initialisation vector): a starting value that randomises a mode such as CBC. It should be unpredictable, and it is sent with the ciphertext (it is not secret).- Nonce (number used once): a value that must be unique for every message under one key. It need not be random or secret, only never repeated.
Purpose: encrypting the same plaintext twice yields different ciphertext, and modes like CTR and GCM get a fresh keystream each time.
In AES- GCM: a 96- bit nonce per record, often a simple counter. Reusing one is fatal, as the next slide shows.

## Page 36
Normal use (per record):
1. \(K\) fixed; nonce \(N =\) counter that never repeats; AAD \(=\) the record header; \(P =\) "TRANSFER 1000".
2. Encrypt: \(C = \mathrm{AES - CTR}_{K,N}(P), \quad T = \mathrm{GCM - Tag}_{K}(N,\mathrm{AAD},C).\)
3. Send \((N,\mathrm{AAD},C,T)\) . Receiver recomputes the tag; any mismatch \(\Rightarrow\) drop the record.
Never reuse a (key, nonce) pair. CTR encrypts with a keystream \(KS = \mathrm{AES - CTR}_{K,N}\) :
\[C_{1} = P_{1}\oplus KS,\qquad C_{2} = P_{2}\oplus KS\Rightarrow C_{1}\oplus C_{2} = P_{1}\oplus P_{2}.\]
The key cancels out: an eavesdropper learns the XOR of two plaintexts without knowing \(K\) and tag forgery also becomes possible. This is why GCM mandates a unique nonce per key.

## Page 37
Case study: read the suite
Suite: TLS_DHE_RSA_WITH_AES_256_GCM_SHA384
- KEX: DHE (ephemeral Diffie-Hellman) \(\Rightarrow\) forward secrecy.- Auth: RSA certificate \(\Rightarrow\) server identity bound via PKI.- Bulk cipher: AES-256-GCM \(\Rightarrow\) confidentiality + integrity tag.- Hash: SHA-384 \(\Rightarrow\) PRF/HKDF and handshake transcript.
Properties: C \(\checkmark\) , I \(\checkmark\) , Auth \(\checkmark\) . Record non- repudiation is not implied.

## Page 38
1. Negotiate suite → protect against downgrade.
2. Authenticate entity (PKI/PSK) → bind identity to keys.
3. Run ephemeral DH (DHE) → derive per-session keys (forward secrecy).
4. Protect records with AEAD or Encrypt+MAC → C & I.
5. App/handshake signatures and audited logs → enable non-repudiation paths.

## Page 39
A closer look: non-repudiation
Non- repudiation: the signer cannot later deny having produced a message or action, and any third party can verify who did it.
Why signatures give it, but MACs and AEAD do not:
A digital signature can only be produced with the private key, which one party alone holds, so it binds the action to that identity. An HMAC or AES- GCM tag uses a shared key, so either party (anyone with the key) could have produced it. A third party cannot tell which, so there is no non-repudiation. This is why the TLS case study said record- level non- repudiation is not implied.

## Page 40
- Signed email (S/MIME, PGP): the sender cannot deny authorship.  - Signed documents and contracts: an e-signature binds a person to the terms.  - Code signing: a vendor cannot deny shipping a given build.  - Financial messaging (e.g., signed payment instructions): the originator cannot disown a transfer.  - Per-entry signed audit logs: an admin cannot deny an action, unlike a shared login where no one can be pinned down.
Takeaway: confidentiality and integrity protect the message; non- repudiation protects accountability for who did it, and that needs asymmetric signatures.

## Page 41
Strong systems = strong choices + where they're enforced.  Cipher suites are contracts. Read them like engineers.