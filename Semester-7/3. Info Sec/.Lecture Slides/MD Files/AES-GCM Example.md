# AES-GCM Example.pdf

## Page 1
AES- GCM: Galois/Counter Mode
Authenticated Encryption with a Fully Worked Example

## Page 2
By the end of this lecture you will be able to:
Explain why we need authenticated encryption (AEAD) and not just a confidentiality mode. Describe the two halves of GCM: CTR- mode encryption and the GHASH authenticator. Read and explain the standard GCM block diagram. Perform multiplication in a binary Galois field \(GF(2^n)\) (toy size by hand). Trace a complete AES- 128- GCM encryption: \(H\) , counters, ciphertext, GHASH, tag. Explain how decryption/verification works and why nonce reuse is catastrophic.

## Page 3
# Motivation

## Page 4
CTM mode recap: \(C_i = P_i \oplus E_K(\text{Counter}_i)\) (a stream cipher built from AES)
- Gives confidentiality, parallelisable, no padding needed.
- But it is malleable: flipping bit \(j\) of \(C_i\) flips bit \(j\) of \(P_i\) after decryption.
Attack example: attacker knows message starts with "PAY \(\) 0100"\(.
XOR the ciphertext with "PAY \(\) 0100"\( \oplus \)PAY \(\) 9900"\( \Rightarrow \) receiver decrypts "PAY \(\) 9900"\(. No key needed, and the receiver cannot tell!
## Goal
We want Confidentiality + Integrity + Authenticity in one primitive: AEAD = Authenticated Encryption with Associated Data.

## Page 5
1
## Inputs
Key K: 128/192/256 bits IV / nonce: 96 bits recommended (unique per message!) Plaintext P: encrypted and authenticated AAD A: authenticated only (e.g., packet headers, sequence numbers)
## Outputs
Ciphertext C (same length as P) Tag T: 128 bits (may be truncated to 96- 128)
## GCM = CTR + GHASH
CTR mode (with AES) \(\rightarrow\) confidentiality GHASH: polynomial hash over \(GF(2^{128})\) keyed by \(H = E_{K}(0^{128})\rightarrow\) integrity Tag \(=\) GHASH \(\oplus E_{K}(J_{0})\) ("encrypt- then- MAC" style) Standard: NIST SP 800- 38D (2007) Designers: McGrew & Viega (2004) Used in: TLS 1.2/1.3, IPsec, SSH, QUIC, WPA3, MACsec

## Page 6
The GCM construction

## Page 7
1. Counter lane (top): IV \(\rightarrow\) Counter 0 (Jo); incr gives Counter 1, 2, ...
2. Encryption lane (middle): \(E_{K}(\mathrm{Counter}_{i})\) is a keystream block; XOR with Plaintext \(i \Rightarrow\) Ciphertext \(i\) .
3. Authentication lane (bottom): running hash
\[X_{i} = (X_{i - 1}\oplus B_{i})\otimes H\]
over Auth Data, Ciphertexts, and finally len(A)||len(C).
Finally: \(T = X_{\mathrm{last}} \oplus E_{K}(\mathrm{Counter} 0)\) .
Note: "multH" is multiplication by \(H = E_{K}(0^{128})\) in \(GF(2^{128})\) — not ordinary integer multiplication.

## Page 8
Let \(n\) = number of 128- bit blocks. All blocks are 16 bytes.
1. Hash subkey: \(H = E_{K}(0^{128})\)
2. Pre-counter block: if \(|IV| = 96\) : \(J_{0} = IV\parallel 0^{31}\parallel 1\) (otherwise \(J_{0} = \mathrm{GHASH}_{H}(IV\parallel \mathrm{pad}\parallel [\mathrm{len}(IV)]_{64}))\)
3. Encrypt (CTR): \(J_{i} = \mathrm{inc}_{32}(J_{i - 1}),\quad C_{i} = P_{i}\oplus E_{K}(J_{i})\) for \(i = 1,\ldots ,n\) (last block: use only as many keystream bytes as needed)
4. Authenticate (GHASH): pad \(A\) and \(C\) with zeros to full blocks, then
\[S = \mathrm{GHASH}_{H}(A\parallel 0^{v}\parallel C\parallel 0^{u}\parallel [\mathrm{len}(A)]_{64}\parallel [\mathrm{len}(C)]_{64})\]
5. Tag: \(T = \mathrm{MSB}_{t}(S\oplus E_{K}(J_{0}))\)
6. Output \((C,T)\) ; the IV and \(A\) are sent in the clear.

## Page 9
With a 96- bit IV, each counter block is
\[\frac{\mathrm{IV}(12\mathrm{bytes})}{\mathrm{fixed per message}}\parallel \mathrm{ctr}(4\mathrm{bytes},\mathrm{big - endian})\]
- \(J_0 = IV\| 00000001 \rightarrow\) reserved for masking the tag- \(J_1 = IV\| 00000002 \rightarrow\) encrypts \(P_1\) - \(J_2 = IV\| 00000003 \rightarrow\) encrypts \(P_2\) , and so on.
inc32 adds 1 modulo \(2^{32}\) to the last 32 bits only; the IV part never changes.
## Consequences
- Max plaintext per message: \((2^{32} - 2)\) blocks \(\approx 64\) GiB.- If an IV is ever repeated under the same key, the same keystream is produced (two-time pad!).

## Page 10
Given blocks \(B_1, \ldots , B_m\) (AAD blocks, then ciphertext blocks, then the length block \(L\) ):
\[X_0 = 0^{128}, \qquad X_i = (X_{i - 1} \oplus B_i) \otimes H, \qquad \text{GHASH}_H(B) = X_m\]
Unrolled (Horner's rule): \(\text{GHASH} = B_1 H^m \oplus B_2 H^{m - 1} \oplus \cdots \oplus B_m H\)
- This is evaluating a polynomial whose coefficients are the data blocks, at the secret point \(H\) .- Changing any block changes the polynomial \(\Rightarrow\) forging requires guessing \(H\) (probability \(\approx m / 2^{128}\) ).- The length block \(L = [\text{len}(A)]_{64} \| [\text{len}(C)]_{64}\) (in bits) prevents moving data between \(A\) and \(C\) or truncation/extension tricks.- GHASH alone is linear (not secure); XOR with the secret mask \(E_K(J_0)\) makes it a one-time MAC.

## Page 11
Arithmetice in GF(2^128)

## Page 12
Each 128- bit block is a polynomial of degree < 128 with coefficients in {0, 1}.
Addition = XOR (coefficients add mod 2). No carries!
Multiplication = multiply polynomials, then reduce modulo the GCM polynomial
\[f(x) = x^{128} + x^{7} + x^{2} + x + 1\]
Same idea you saw in AES's MixColumns over \(GF(2^8)\) with \(x^8 + x^4 + x^3 + x + 1\) .
## GCM's bit-order convention ("reflected")
The leftmost (most significant) bit of the block is the coefficient of \(x^0\) , the rightmost is \(x^{127}\) . So the reduction constant \(x^7 + x^2 + x + 1\) is written as \(R = 11100001\| 0^{120} = E1\) 00 ...00.

## Page 13
1. Write as polynomials
3. Reduce \((\deg \geq 4)\)
\[a(x) = x^{3} + x + 1,\quad b(x) = x^{2} + 1\]
\[x^{5} = x\cdot x^{4}\equiv x(x + 1) = x^{2} + x\] \[\Rightarrow (x^{2} + x) + x^{2} + x + 1\] \[= 1\]
2. Multiply (XOR the partial products)
\[a(x)b(x) = (x^{5} + x^{3} + x^{2})\oplus (x^{3} + x + 1)\] \[\qquad = x^{5} + x^{2} + x + 1\]
Result: 1011 \(\otimes\) 0101 = 0001 (they are multiplicative inverses!)
GCM does exactly this, just with 128- bit polynomials and \(f(x) = x^{128} + x^{7} + x^{2} + x + 1\) .

## Page 14
Algorithm 1 of SP 800- 38D (Z = X ⊗ Y)
1. \(Z \leftarrow 0, \quad V \leftarrow Y\)
2. for \(i = 0\) to 127 (bits of \(X\) from the left):
if \(x_{i} = 1\) : \(Z \leftarrow Z \oplus V\) (add) if \(\mathrm{LSB}(V) = 0: V \leftarrow V \gg 1\) else: \(V \leftarrow (V \gg 1) \oplus R\) (multiply by \(x\) and reduce)
3. return Z
Right- shift = multiply by \(x\) (because of the reflected bit order).
## Python (used to verify our example)
R = 0xE1 < 120 def gmul(X, Y): Z, V = 0, Y for i in range(127, - 1, - 1): if (X > i) & 1: Z ^= V if V & 1: V = (V > 1) ^ R else: V = V > 1 return Z
Real implementations use lookup tables or the CPU's PCLMULQDQ (carry- less multiply) instruction.

## Page 15
Worked example: AES-128-GCM

## Page 16
We encrypt two plaintext blocks with one AAD block — exactly the shape of the diagram.

| Item | Value (hex) | Meaning |
|---|---|---|
| K | 00010203 04050607 08090a0b 0c0d0e0f | AES-128 key |
| IV | cafebabe facedbad decaf888 | 96-bit nonce |
| A | 46726f6d 3a485120 546f3a55 6e697437 | "From: HQ To: Unit7" |
| P1 | 41747461 636b2061 74206461 776e2121 | "Attack at dawn!" |
| P2 | 52657472 65617420 61742064 75736b21 | "Retreat at dusk!" |

## Page 17
Step 1: Derive the hash subkey H
Encrypt the all- zero block with the key:
\[H = E_{K}(0^{128}) = \mathrm{AES}_{K}(00000000 00000000 00000000 00000000)\]
\[H = c6a13b37 878f5b82 6f4f8162 a1c8d879\]
- \(H\) depends only on the key, so it is computed once per key and reused for every message.
- \(H\) is secret: anyone who learns \(H\) can forge tags (when nonces repeat, \(H\) can be recovered — see later).
- \(H\) is the "point" at which the GHASH polynomial is evaluated.

## Page 18
Step 2: Build the counter blocks
\(IV\) is 96 bits, so \(J_0 = IV\| 0^{31}\| 1\) , then increment the last 32 bits.

| Block | Counter block | EK(counter) | Used for |
|---|---|---|---|
| J0 | cafebabe facedbad decaf888 00000001 | a945054a ec8b8f4e 4bd1e17f 0557f09a | tag mask |
| J1 | cafebabe facedbad decaf888 00000002 | 8979c7b6 85f78101 aa10c988 5dfaa0e7 | P1 |
| J2 | cafebabe facedbad decaf888 00000003 | 860b3824 5bebb0a5 31e9167b 7627edd1 | P2 |

- Three AES calls on counters + one for \(H = 4\) AES calls in total.- All \(E_K(J_i)\) are independent \(\Rightarrow\) can be computed in parallel (or in advance, before \(P\) is known).

## Page 19
Step 3: Encrypt \(P_1\) (CTR mode, byte by byte)
\(C_1 = P_1 \oplus E_K(J_1)\) (each pair of hex digits is one byte)

| Byte # | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 (char) | A | t | t | a | c | k | | a | t | | d | a | w | n | ! | ! |
| P1 | 41 | 74 | 74 | 61 | 63 | 6b | 20 | 61 | 74 | 20 | 64 | 61 | 77 | 6e | 21 | 21 |
| E_K(J1) | 89 | 79 | c7 | b6 | 85 | f7 | 81 | 01 | aa | 10 | c9 | 88 | 5d | fa | a0 | e7 |
| C1 | c8 | 0d | b3 | d7 | e6 | 9c | a1 | 60 | de | 30 | ad | e9 | 2a | 94 | 81 | c6 |

Check byte 0 in binary:
\[41 = 0100 0001, 89 = 1000 1001 \Rightarrow 0100 0001 \oplus 1000 1001 = 1100 1000 = c8\]
\(C_1 = c80db3d7 e69ca160 de30ade9 2a9481c6\)

## Page 20
Step 3 (cont.): Encrypt \(P_2\)

| | |
|---|---|
| P2 = | 52657472 65617420 61742064 75736b21 (“Retreat at dusk!”) |
| ⊕ EK(J2) = | 860b3824 5bebb0a5 31e9167b 7627edd1 |
| C2 = | d46e4c56 3e8ac485 509d361f 035486f0 |

Ciphertext so far:
\[C = C_{1}\| C_{2} = c80b3d7e69ca160de30ade92a9481c6 d46e4c563e8ac485509d361f035486f0\]
- Ciphertext length = plaintext length (no padding, no expansion apart from the tag).- Up to here this is plain CTR mode. Now we add integrity.

## Page 21
The GHASH input is the sequence of 128- bit blocks
\[B_{1} = A,B_{2} = C_{1},B_{3} = C_{2},B_{4} = L\]
Length block \(L = [\mathsf{len}(A)]_{64}\parallel [\mathsf{len}(C)]_{64}\) , lengths in bits:
\[\mathsf{len}(A) = 128 = 0x80\Rightarrow 000000000000000100\]
\[\mathsf{len}(C) = 256 = 0x100\Rightarrow 000000000000000100\]
\[L = 000000000000000000000000000100\]
(If \(A\) or \(C\) were not a multiple of 16 bytes, we would first pad each with zero bytes up to a full block.)

## Page 22
Step 4b: Run GHASH \(X_{i} = (X_{i - 1} \oplus B_{i}) \otimes H\)

| i | Block Bi | Xi-1 ⊕ Bi | Xi = (Xi-1 ⊕ Bi) ⊗ H |
|---|---|---|---|
| 0 | — | — | X0 = 0000000 0000000 0000000 0000000 |
| 1 | A 46726f6d 3a485120 546f3a55 6e697437 | d08fdcf9 477ebe42 33220510 bfee2c7b | 2C118826f2e a1e21f22 ed12a8f9 957aadbd |
| 2 | C1 c80db3d7 e69ca160 de30ade9 2a9481c6 | 9862d221 2b097c2b 483e38f9 a261e7bd | 3C24c0c9e77 1583b8ae 18a30ee6 a135614d |
| 3 | C2 d46e4c56 3e8ac485 509d361f 035486f0 | e38a1137 d5fd18d9 a28350db 405cbd64 | 4Le38a1137 d5fd1859 a28350db 405cbc64 |
| 4 | L 00000000 00000000 00000000 00000100 | 8910e955 f5f09fdb b730f2b9 3b36c077 | 8910e955 f5f09fdb b730f2b9 3b36c077 |

- \(B_{1}..B_{4} = A, C_{1}, C_{2}, L\) (values on previous slides). Row 1: \(X_{0} = 0\) , so \(X_{0} \oplus A = A\) . Then multiply by \(H\) in \(GF(2^{128})\) .
- Row 4: XOR with \(L\) only changes the bytes where \(L\) is non-zero \((d9 \oplus 80 = 59, bd \oplus 01 = bc)\) .
- Each \(\otimes H\) is one run of the shift-and-add algorithm (128 iterations).
\[S = \mathrm{GHASH}_{H}(A,C) = X_{4} = 8910e955 f5f09fdb b730f2b9 3b36c077\]

## Page 23
Mask the GHASH output with the encrypted pre- counter block:
\[S = 8910e955f5f09fdbb730f2b93b36c077\]
\[\oplus E_K(J_0) = a945054aec8b8f4e4bd1e17f0557f09a\]
\[T = 2055ec1f197b1095fcef13c6 3e6130ed\]
Check first byte: \(89 \oplus a9 = 10001001 \oplus 10101001 = 00100000 = 20 \lor\)
- Why mask? GHASH is linear in the data; without the secret one-time pad \(E_K(J_0)\) an attacker could solve for \(H\) .- \(E_K(J_0)\) is different for each nonce, so each tag is masked with a fresh value.

## Page 24
Transmitted: \(IV \parallel A \parallel C \parallel T\)
- \(IV =\) cafeabefacedbaddecaf888- \(A =\) "From:HQ To:Unit7" (in clear)- \(C =\) c80db3d7e69ca160de30ade92a9481c6d46e4c563e8ac485509d361f035486f0- \(T =\) 2055ec1f197b1095fcef13c63e6130ed
Verify it yourself (Python, pip install cryptography):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM  K = bytes(range(16))  IV = bytes.fromhex("cafeabefacedbaddecaf888")  out = AESGCM(K).encrypt(IV, b"Attack at dawn!!Retreat at dusk!",  b"From:HQ To:Unit7")  print(out[- 16].hex(), out[- 16:].hex()) # C, T

## Page 25
Decryption and verification

## Page 26
Receiver has \(K\) and gets \((IV, A, C, T)\) :
1. Recompute \(H = E_{K}(0^{128})\) and \(J_{0} = IV\| 0^{31}\| 1\) . 
2. Recompute \(S^{\prime} = \mathrm{GHASH}_{H}(A\| C\| L)\) — note: GHASH runs over the ciphertext, so no decryption is needed yet. 
3. Compute \(T^{\prime} = S^{\prime}\oplus E_{K}(J_{0})\) . 
4. If \(T^{\prime}\neq T\) (constant-time comparison) \(\Rightarrow\) output FAIL and release nothing. 
5. Otherwise \(P_{i} = C_{i}\oplus E_{K}(J_{i})\) (same keystream as encryption). 
## Important
Decryption uses only \(E_{K}\) (AES encryption) — the AES inverse cipher is never needed. Never return (or act on) unverified plaintext.

## Page 27
Attacker flips the lowest bit of the first ciphertext byte: c8 → c9.
\[C_1' = c90db3d7 e69ca160 de30ade9 2a9481c6\]
## Without authentication (plain CTR)
- Decrypts to "@ttack at dawn!!" 
- 41 ('A') → 40 ('@'): a predictable, controllable change. 
- Receiver cannot detect it. 
## With GCM
- Receiver recomputes the tag: \(T' = 318816f5 5a0ab5af 8acdeb7d\) b5e09829- Received \(T = 2055ec1f 197b1095\) fcef13c6 3e6130ed- \(T' \neq T \Rightarrow\) reject. One flipped bit changes the whole tag. 
Same happens if the attacker modifies the AAD (e.g., changes Unit7 to Unit8).

## Page 28
# Security considerations

## Page 29
If two messages use the same \((K, IV)\) :
1. Confidentiality breaks: same keystream \(\Rightarrow C \oplus C' = P \oplus P'\) (two-time pad). 
2. Authenticity breaks ("forbidden attack", Joux 2006): both tags share the mask \(E_K(J_0)\) , so
\[T \oplus T' = \mathrm{GHASH}_H(A, C) \oplus \mathrm{GHASH}_H(A', C')\]
is a known polynomial in \(H\) . Solving it reveals \(H \Rightarrow\) attacker can forge any message. 
Real- world: 2016 study found \(>70,000\) HTTPS servers reusing GCM nonces (Böck et al., "Nonce- Disrespecting Adversaries"). 
## Rules of thumb
- Use a 96-bit IV built from a counter (TLS 1.3: sequence number \(\oplus\) static IV).- With random IVs, limit to \(2^{32}\) messages per key (NIST).- Need misuse-resistance? Use AES-GCM-SIV (RFC 8452).

## Page 30
- Tag length: use the full 128 bits; shorter tags (e.g., 32/64 bits) allow practical forgeries (Ferguson 2005). 
- IV length: stick to 96 bits; other lengths go through GHASH and are slower and riskier. 
- Limits per invocation: \(\operatorname {len}(P) \leq 2^{39} - 256\) bits \((\approx 64 \mathrm{GiB})\) ; \(\operatorname {len}(A) \leq 2^{64} - 1\) bits. 
- Performance: AES-NI + PCLMULQDQ give <1 cycle/byte on modern CPUs. 
- Side channels: table-based GHASH can leak via cache timing; use constant-time or hardware implementations. 
- GMAC: GCM with empty \(P =\) authentication only (MAC).

| Protocol | AES-GCM usage |
|---|---|
| TLS 1.3 | TLS_AES_128_GCM_SHA256, TLS_AES_256_GCM_SHA384 |
| IPsec ESP | RFC 4106 |
| SSH | aes128-gcm@openssh.com |
| Wi-Fi WPA3 | GCMP-256 |

## Page 31
Aes-CBC + HMAC-SHA256 AES-GCM

| | AES-CBC + HMAC-SHA256 | AES-GCM |
|---|---|---|
| Security goal | Conf. + integrity (if EtM) | Conf. + integrity (AEAD) |
| Passes over data | 2 (encrypt, then MAC) | 1 (CTR + GHASH together) |
| Keys | 2 (enc + MAC) | 1 |
| Parallelisable | Decrypt only | Encrypt and decrypt |
| Padding | Yes (padding-oracle risk) | No |
| Nonce misuse | IV reuse leaks little | Catastrophic |
| Speed (with HW) | Slower | Very fast |

## Page 32
# Practice

## Page 33
1. In \(GF(2^{4})\) with \(f(x) = x^{4} + x + 1\) , compute \(0110 \otimes 0011\) and \(1000 \otimes 0010\) . 
2. For our example, what is \(J_{5}\) ? What is \(L\) if \(A\) is 20 bytes and \(P\) is 40 bytes? 
3. How many AES calls and how many \(GF(2^{128})\) multiplications are needed for 3 AAD blocks and 10 plaintext blocks? 
4. Explain why the receiver can verify the tag before decrypting anything. 
5. Alice sends two messages with the same \(K\) and \(IV\) . Bob's adversary knows \(P\) for the first one. What can they learn about the second? What can they forge? 
6. Modify the Python snippet: change one character of the AAD and confirm that decryption raises InvalidTag.

## Page 34
- AES-GCM = AES in CTR mode (confidentiality) + GHASH over \(GF(2^{128})\) (integrity)  - AAD.  - Five steps: \(H = E_K(0); J_0 = IV\| 0^{31}\| 1; C_i = P_i \oplus E_K(J_i); S = GHASH_H(A, C, L); T = S \oplus E_K(J_0).\)  - AAD is authenticated but not encrypted; the length block binds the sizes of A and C.  - Receiver verifies first, then decrypts; any change in IV, A, C, or T is detected.  - The nonce must never repeat under the same key. 
## References
NIST SP 800- 38D (2007); McGrew & Viega, "The Galois/Counter Mode of Operation (GCM)" (2004); Joux, "Authentication failures in NIST version of GCM" (2006); Böck et al., USENIX WOOT 2016; Paar & Pelzl, Understanding Cryptography; Aumasson, Serious Cryptography.