# Week-9-Diffie-H.pdf

## Page 1
# Diffie-Hellman

## Page 2
Why Diffie- Hellman?
- Asymmetric crypto (RSA) is strong but slow for bulk data.- Symmetric crypto (AES) is fast but needs a shared key.- Diffie-Hellman securely creates that shared key over an open channel.

[Image Description: Diagram showing Diffie-Hellman generating a shared secret. On the left, "AES / DES (Encrypt)" and on the right "AES / DES (Decrypt)". A vertical arrow in the middle labeled "Diffie-Hellman Key (Generates Shared Secret)" points down to a horizontal arrow connecting the two, labeled "Shared Key (K)".]

So, the problem we now need to solve is secure key agreement and that's exactly what the Diffie- Hellman method achieves, forming the foundation for today's secure protocols like TLS

## Page 3
We already covered
- Classical Ciphers
- Modern Symmetric (AES, DES)
- Modern Asymmetric (RSA)

## Page 4
Classical Ciphers

| Cipher | Core Idea | Strength | Weakness |
|---|---|---|---|
| ROT13 | Substitution | Very simple | Extremely weak (easily reversed) |
| Caesar | Shift | Easy to implement | Only 25 possible keys |
| Affine | Linear mapping | Slightly stronger | Breakable by frequency analysis |
| Vigenère | Polyalphabetic substitution | Hides letter frequency | Breakable by frequency analysis |
| Rail Fence | Transposition | Adds diffusion | Breakable by frequency analysis |
| Columnar | Permutation | Visually confusing | Breakable by frequency analysis |

## Page 5
5
## Modern(Symmetric)

| Cipher | Core Idea | Strength | Weakness |
|---|---|---|---|
| AES | Block cipher | Highly secure, efficient | Key management in networks |
| DES | Feistel network | Historically important | Too short key (56-bit) |

## Page 6
6

## Page 7
Diffie-Hellman
<center>Figure 15.9 Diffie-Hellman method </center>

[Image Description: Diagram showing the Diffie-Hellman key exchange between Alice and Bob. The values of \(p\) and \(g\) are public. 
1. Alice computes R1 = g^x mod p.
2. Alice sends R1 to Bob.
3. Bob computes R2 = g^y mod p.
4. Bob sends R2 to Alice.
5. Alice computes K = (R2)^x mod p.
6. Bob computes K = (R1)^y mod p.
The shared secret key is K = g^xy mod p.]

Whitfield Diffie and Martin Hellman in 1976

Diffie- Hellman = Key Exchange Protocol AES/DES = Data Encryption Algorithms

## Page 8
Diffie- Hellman

[Image Description: A detailed visual example of Diffie-Hellman. 
Prime p = 23, Generator g = 5.
Alice's private x = 6. R1 = g^x mod p = 5^6 mod 23 = 8.
Bob's private y = 15. R2 = g^y mod p = 5^15 mod 23 = 19.
Alice derives the shared key: KA = (R2)^x mod p = 19^6 mod 23 = 2.
Bob derives the same shared key: KB = (R1)^y mod p = 8^15 mod 23 = 2.
Shared secret key: K = 2 = g^xy mod p.
A box says "What an eavesdropper sees" pointing to the public values. Another box says "Only p, g, R1, R2; the value of K cannot be derived without x or y".]

[Image Description: Another visual representation of the Diffie-Hellman method, similar to the previous one, showing Alice and Bob exchanging R1 and R2 to derive the shared secret key K. On the right, a classic diagram (Figure 15.9) is shown with Alice and Bob exchanging keys. An arrow at the bottom indicates this leads to "AES/DES..." for "Secure Information Exchange".]

## Page 9
Example
Let us give a trivial example to make the procedure clear. Our example uses small numbers, but note that in a real situation, the numbers are very large. Assume that \(g = 7\) and \(p = 23\) . The steps are as follows:
1. Alice chooses \(x = 3\) and calculates \(\mathrm{R}_1 = 7^3\) mod \(23 = 21\) .
2. Bob chooses \(y = 6\) and calculates \(\mathrm{R}_2 = 7^6\) mod \(23 = 4\) .
3. Alice sends the number 21 to Bob.
4. Bob sends the number 4 to Alice.
5. Alice calculates the symmetric key \(\mathrm{K} = 4^3\) mod \(23 = 18\) .
6. Bob calculates the symmetric key \(\mathrm{K} = 21^6\) mod \(23 = 18\) . The value of K is the same for both Alice and Bob; \(g^{xy}\) mod \(p = 7^{18}\) mod \(35 = 18\) .

## Page 10
# Diffie-Hellman Vs RSA

## Page 11
Key Generation
## RSA Key Generation Example
Choose two prime numbers: \(p = 13\) \(q = 11\) Compute: \(n = p\times q = 13\times 11 = 143\) Compute Euler's Totient: \(\phi (n) = (p - 1)(q - 1) = 12\times 10 = 120\) Choose \(e\) such that Pick \(e = 13\) Compute \(d\) the multiplicative inverse of \(e\bmod \phi (n)\) \(e\times d\equiv 1\) (mod 120) Pick \(e = 13\) Compute \(d\) the multiplicative inverse of \(e\bmod \phi (n)\) \(e\times d\equiv 1\) (mod 120) \(d = 37\) Keys: Public Key \(=\) (e,n) \(=\) (13,143) Private Key \(=\) (d,n) \(=\) (37,143)
## Algorithm 10.2 RSA Key Generation
RSA_Key_Generation{Select two large primes \(p\) and \(q\) such that \(p\neq q\) . \(n\gets p\times q\) \(\phi (n)\gets (p - 1)\times (q - 1)\) Select \(e\) such that \(1< e< \phi (n)\) and \(e\) is coprime to \(\phi (n)\) \(d\gets e^{- 1}\bmod \phi (n)\) // \(d\) is inverse of \(e\) modulo \(\phi (n)\) Public_key \(\gets\) (e,n) // To be announced publicly Private_key \(\gets d\) // To be kept secret return Public_key and Private_key

In RSA, \(e\) and \(n\) are announced to the public; \(d\) and \(\Phi\) are kept secret.

## Page 12
Diffie- Hellman

[Image Description: A side-by-side comparison of Diffie-Hellman (left) and RSA (right).
Left (DH): Shows the Alice/Bob key exchange with numbers (p=23, g=5, x=6, y=15, R1=8, R2=19, K=2). Text: "Only p, g, R1, R2; the value of K cannot be derived without x or y". Text at bottom: "Diffie-Hellman: used only for key exchange; relies on discrete logarithms".
Right (RSA): Shows the key generation steps: Choose p=13, q=11. Compute n=143. Compute totient phi(n)=120. Choose e=13. Compute d=37. Keys: Public (13,143), Private (37,143). Text at bottom: "RSA: used for both encryption and key exchange; relies on factoring large primes".]

## Page 13
13

## Page 14
DH, RSA, AES/DES, CA

[Image Description: A diagram showing how different cryptographic primitives fit together in a system. 
Left side: A user with a Private Key generating a Digital Signature, verified by a Public Key. RSA is used.
Right side: A user with a Private Key generating a Digital Signature, verified by a Public Key. RSA is used.
Top: Diffie-Hellman is used between the two users to establish a shared key.
Middle: AES/DES blocks are used to encrypt/decrypt the message (C) between the two users.
Bottom: A Certificate Authority (CA) issues Public Keys to confirm trust.
Text on right: (1) Diffie-Hellman -> builds the key, (2) AES/DES -> protects the data, (3) RSA -> authenticates the sender, (4) CA -> confirms the trust.]

## Page 15
Summary of Cryptography
- Classical Ciphers (Caesar, Vigenère... etc)↓Issue: Easy to break, weak keys, pattern- based
- Modern Ciphers: Symmetric (DES, AES)↓Fix: Strong math & fast encryptionIssue: Key distribution problem
- Modern Ciphers: Asymmetric (Diffie-Hellman, RSA)↓Fix: Secure key exchange & authenticationOutcome: Combine both \(\rightarrow\) Hybrid encryption (used in TLS/HTTPS)