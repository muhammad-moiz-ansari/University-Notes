# Week-7-DES-Aadil ur Rehman.pdf

## Page 1
Block Ciphers - DES and AES INFORMATION SECURITY

## Page 2
Agenda
Block vs. Stream Ciphers Principles of Block Ciphers Feistel Cipher Structure DES - Algorithm Number theory related to AES AES - Algorithm Encryption Modes

## Page 3
The Problem in Cryptography
- Early ciphers (like substitution or transposition) had visible statistical patterns.
- Plaintext patterns (like repeated letters, common digrams, frequency of 'E', 'TH', etc.) would still show up in ciphertext.
- Attackers could exploit these with frequency analysis to break the cipher.
- Also, in some ciphers, the relationship between key -> ciphertext was too simple, making it easier to guess the key.

## Page 4
Types of Symmetric Ciphers
## Block Ciphers
Process fixed- size blocks of plaintext (e.g., 64 or 128 bits) DES and AES are block ciphers
## Stream Ciphers
Encrypt data bit by bit or byte by byte Faster but more sensitive to key reuse

## Page 5
5
## Block vs. Stream Ciphers
A stream cipher is one that encrypts a digital data stream one bit or one byte at a time. Examples of classical stream ciphers are the autokeved Vigenere cipher and the Vernam cipher. The bit- stream generator must be implemented as an algorithmic procedure, so that the cryptographic bit stream can be produced by both users.
A block cipher is one in which a block of plaintext is treated as a whole and used to produce a ciphertext block of equal length. Examples of block ciphers are Playfair, DES, AES. The two users share a symmetric encryption key

## Page 6
4- bit input

[Image Description: Figure 4.2 General n-bit-n-bit Block Substitution (shown with n = 4). A 4-bit input goes into a "4 to 16 decoder" block. The output lines cross over each other (permutation/substitution) and go into a "16 to 4 encoder" block, which produces a 4-bit output.]

## Page 7
Solution by Confusion & Diffusion
## Confusion
Makes the relationship between the encryption key and the ciphertext complex and non- linear.
Prevents attackers from guessing the key even if they know part of the ciphertext.
In DES: S- boxes add this non- linearity.
## Diffusion
Spreads the plaintext statistics across the ciphertext.
Ensures that changing 1 bit of plaintext changes many bits of ciphertext (also called avalanche effect).
In DES: S- box permutations + multiple rounds spread the influence.

## Page 8
Block Cipher Principles
- Most symmetric block ciphers are based on a Feistel Cipher Structure
Mathematical Reversibility: Requires a 1- to- 1 mapping for all \(2^{n}\) possible blocks so that every unique input produces a unique output.
Efficient Decryption: Guarantees that recovering the original plaintext from ciphertext is fast and computationally easy when using the correct key.
Substitution Avoidance: Prevents the need for a giant, impractical lookup table containing \(2^{64}\) entries for a standard 64- bit block.
Component- Based Design: Builds the cipher out of smaller, repeating execution stages to approximate an ideal, massive substitution network.

## Page 9
Fiestel Cipher
The Feistel Cipher is not a complete cipher itself, but a design model used to build many block ciphers, such as DES.
It provides a simple way to build secure encryption and decryption algorithms.
The only difference: during decryption, the round keys are applied in reverse order.

## Page 10
Key Features of Feistel Cipher
- Works on blocks of data (not on individual characters like substitution ciphers).
- The plaintext block is split into two halves: left (L) and right (R).
- In each round, one half is modified using a function of the other half and a round key.
- Multiple rounds make the cipher stronger.
- Same process is used for both encryption and decryption

## Page 11
Toy example of Feistel structure (simplified, not the full process)

## Page 12
Toy Example
Consider the following small setup.
Block size: 8 bits (split into 4 + 4 bits). Rounds: 2 rounds. Keys: K1 and K2, each 4 bits. f function: Just XOR with the key (very simple).

[Image Description: A detailed diagram of the Feistel network in DES. Input goes to "initial permutation". Split into L0 and R0. R0 goes to function 'f' with K1. The output is XORed with L0 to produce R1. L1 is R0. This repeats for 16 rounds with K1 to K16. The preoutput is L16 and R16. Finally, an "inverse initial perm" produces the output.]

## Page 13
Toy Example
• Example: Encrypting letter "A"
• "A" in ASCII = 01000001 (8 bits).
• Split into two halves:
• L0 = 0100 (left 4 bits = "4" in decimal)
• R0 = 0001 (right 4 bits = "1" in decimal)

[Image Description: Same detailed Feistel network diagram as Page 12.]

## Page 14
Toy Example
• Round 1 (with K1 = 1111)
• L1 = RO = 0001
• R1 = LO ⊕ f(RO, K1)
• f(RO, K1) = RO ⊕ K1 = 0001 ⊕ 1111 = 1110
• R1 = 0100 ⊕ 1110 = 1010
• Output of Round 1: (L1, R1) = (0001, 1010)

[Image Description: Same detailed Feistel network diagram as Page 12.]

## Page 15
Toy Example
• Round 2 (with K2 = 0011)
• L2 = R1 = 1010
• R2 = L1 ⊕ f(R1, K2)
• f(R1, K2) = R1 ⊕ K2 = 1010 ⊕ 0011 = 1001
• R2 = 0001 ⊕ 1001 = 1000
• Output of Round 2: (L2, R2) = (1010, 1000)

[Image Description: Same detailed Feistel network diagram as Page 12.]

## Page 16
Toy Example
Pre- output (swap halves)
Swap L2 and \(\mathrm{R2}\longrightarrow (1000,1010)\)
Ciphertext (final output)
Combine: (this is the encrypted form of "A" in our toy cipher). 10001010 which is 138 and in symbol its \(\hat{\mathbf{S}}\) , but in Hex its 8A

[Image Description: Same detailed Feistel network diagram as Page 12.]

## Page 17
In DES, the sender and receiver share only the main secret key. The ciphertext is sent, and each side independently generates the round subkeys from that key

## Page 18
How Decryption works?

[Image Description: Same detailed Feistel network diagram as Page 12.]

## Page 19
DecryptionCiphertext (after the encryption's final swap): \(=(1000,1010)\)
Round 1 (use K2 = 0011):
- L1'=R0'=1010
- f(R0',K2)=1010®0011=1001
- R1'=L0'®f=1000®1001=0001
- → Output: (1010, 0001)
Round 2 (use K1 = 1111):
- L2'=R1'=0001
- f(R1',K1)= 0001® 1111 = 1110
- R2'=L1'®f = 1010®1110 = 0100
- → Output: (0001, 0100)
Final swap (inverse of encryption's pre-output swap): (0100, 0001) → 01000001 => ASCII 'A'

[Image Description: Same detailed Feistel network diagram as Page 12.]

## Page 20
Data Encryption Standard (DES)

## Page 21
# INTRODUCTION
The Data Encryption Standard (DES) is a symmetric-key block cipher published by the National Institute of Standards and Technology (NIST).

## Page 22
In 1973, NIST published a request for proposals for a national symmetric- key cryptosystem. A proposal from IBM, a modification of a project called Lucifer, was accepted as DES. DES was published in the Federal Register in March 1975 as a draft of the Federal Information Processing Standard (FIPS).

## Page 23
DES BASICS
- Block cipher: Works on 64-bit blocks.
- Key size: 64-bit input key (56 effective bits, 8 parity bits).
- Structure: Based on Feistel network (16 rounds).
- Operations used: Permutations, XOR, shifts.
- Input/Output: 64-bit plaintext \(\rightarrow\) 64-bit ciphertext.
- Security: Was strong in 1970s but now considered weak due to small key size

[Image Description: Block diagram of DES cipher. 64-bit plaintext enters, 56-bit key enters from the right, 64-bit ciphertext exits downwards.]

## Page 24
Overview DES is a block cipher, as shown in Figure.

[Image Description: "Encryption and decryption with DES" diagram. Left side: Encryption block (DES cipher) takes 64-bit plaintext and 56-bit key, outputs 64-bit ciphertext. Right side: Decryption block (DES reverse cipher) takes 64-bit ciphertext and 56-bit key, outputs 64-bit plaintext.]

## Page 25
64-bit plaintext

[Image Description: General structure of DES diagram. 64-bit plaintext goes to Initial permutation, then through Rounds 1-16, then Final permutation to 64-bit ciphertext. A Round-key generator on the right takes a 56-bit cipher key and produces K1 to K16 (48-bit each) for the rounds.]

## Page 26
DES Workflow

[Image Description: Block diagram of a Feistel network. Plaintext block is divided into L and R. Round 1 applies F(K,R) and XORs with L, then swaps. This repeats for N rounds. Output is the Ciphertext block.]

## Page 27
Now let’s try one round of 64- bit one block (DES Block)

## Page 28
64-bit plaintext

[Image Description: General structure of DES diagram, identical to Page 25.]

## Page 29
The encryption process is made of two permutations (P- boxes), which we call initial and final permutations, and sixteen Feistel rounds.

## Page 30
(Note: This page consists of a long, garbled string of repetitive numbers like "1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 2...", likely a rendering artifact of a bit stream.)

## Page 31
58 50 42 34 26 18 10 02 60 52 44 36 28 20 12 04 62 54 46 38 30 22 14 06 64 56 48 40 32 24 16 08 57 49 41 33 25 17 09 01 59 51 43 35 27 19 11 03 61 53 45 37 29 21 13 05 63 55 47 39 31 23 15 07
A = 01000001 00000000 00000000 00000000 00000000 00000000 00000000000000000000000000000000000000000000000000000000000000

## Page 32
DES input and IP

[Image Description: Two diagrams. Left: Detailed Feistel round diagram showing L0, R0, K1, f function, and XOR producing L1 and R1. Right: General DES structure diagram. A green arrow points from the left diagram to the "Round 1" block of the right diagram.]

LO = 00000001 00000000 00000000 00000001 RO = 00000000 00000000 00000000 00000000

## Page 33
64 Bit Key to 48- bit rounded key
Start with Key: 64 bits
1. Remove 8 parity bits \(\rightarrow\) 56 bits picked using PC-1
2. Split into two halves \(\left(\mathrm{C}_{0^{\prime}}\mathrm{D}_{0}\right)\) , each 28 bits
3. Left shift by x bits for each Round (Shifting table)
4. Apply PC-2 (pick 48 bits) \(\rightarrow\) K1

[Image Description: Top: Shifting table. Rounds 1, 2, 9, 16 = one bit. Others = two bits. Bottom: Key schedule diagram showing 64-bit key going through PC-1 to become 56 bits, splitting into two 28-bit halves, shifting left, and going through Compression P-box to output Round key 1 (48 bits). This repeats for 16 rounds.]

## Page 34
K = 00010011 00110100 01010111 01111001 10011011 10111100 11011111 11110001
we get the 56-bit permutation
K+ = 1111000 0110011 0010101 0101111 0101010 1011001 1001111 0001111

Next, split this key into left and right halves, \(C_0\) and \(D_0\), where each half has 28 bits.
**Example:** From the permuted key K+, we get
\(C_0\) = 1111000 0110011 0010101 0101111
\(D_0\) = 0101010 1011001 1001111 0001111

[Image Description: Two tables. (a) Input Key (8x8 grid numbered 1-64). (b) Permuted Choice One (PC-1) (8x7 grid with specific bit numbers).]

## Page 35
1. Now, we need 16 blocks:
\(C_n\) and \(D_n\), 1 ≤ n ≤ 16
\(C_n = \text{LeftShift}(C_{n-l})\)
\(D_n = \text{LeftShift}(D_{n-l})\)

(d) Schedule of Left Shifts
| Round number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bits rotated | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 |

\(C_0 = 111100001100110011001010101011111\)
\(D_0 = 010101010110011001111100011111\)
\(C_1 = 111000011001100110010101011111\)
\(D_1 = 10101010110011001111000111110\)
\(C_2 = 110000110011001100101010111111\)
\(D_2 = 0101010110011001111000111101\)

## Page 36
We now form the keys \(K_n\), for 1 ≤ n ≤ 16, by applying the following permutation table to each of the concatenated pairs \(C_n D_n\).
Each pair has 56 bits, but PC- 2 only uses 48 of these, Therefore, the first bit of \(\kappa_n\) is the 14th bit of \(C_n D_n\), the second bit the 17th, and so on, ending with the 48th bit of \(\kappa_n\) being the 32th bit of \(C_n D_n\).
\(C_1D_1 = 1110000 1100110 0101010 1011111 1010101 0110011 0011110 0011110\)
\(K_1 = 000110 110000 001011 101111 111111 000111 000001 110010\)
Now, we have a \(K_1 = > 48\) bit key for Round 1 Do the same for \(K_n\), for 1 ≤ n ≤ 16

| 14 | 17 | 11 | 24 | 1 | 5 | 3 | 28 | 15 | 6 | 21 | 10 | 23 | 19 | 12 | 4 | 26 | 8 | 16 | 7 | 27 | 20 | 13 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41 | 52 | 31 | 37 | 47 | 55 | 30 | 40 | 51 | 45 | 33 | 48 | 44 | 49 | 39 | 56 | 34 | 53 | 46 | 42 | 50 | 36 | 29 | 32 |

## Page 37
A DES Round
\(L0 = 00000001\ 00000000\ 00000000\ 00000001\)
\(R0 = 00000000\ 00000000\ 00000000\ 00000000\)
\(K_i = 000110\ 110000\ 001011\ 101111\ 111111\ 000111\ 000001\ 110010\)
\(L_i = R_{i-1}\)
\(R_i = L_{i-1} \oplus F(R_{i-1}, K_i)\)
\(F(R_{i-1}, K_i) = P(S(K_i \oplus E(R_{i-1}))\)
\(L1 = R0 = 00000000\ 00000000\ 00000000\ 00000000\)
\(R1 = L0 \oplus P(S(K_1 \oplus E(R_0))\)

[Image Description: Diagram of a single DES Round. 32-bit \(L_{i-1}\) and \(R_{i-1}\) enter. \(R_{i-1}\) goes through a Mixer function \(f(R_{i-1}, K_i)\) and XORs with \(L_{i-1}\). A Swapper swaps the halves to output \(L_i\) and \(R_i\).]

## Page 38
Expansion (E-Box Table: From 32 bit to 48 bit)

[Image Description: Diagram showing the E-box expansion. 32-bit input (8 blocks of 4 bits) is expanded to 48-bit output (8 blocks of 6 bits) by duplicating adjacent bits at the boundaries of each 4-bit block.]

| 32 | 1 | 2 | 3 | 4 | 5 | 4 | 5 | 6 | 7 | 8 | 9 | 8 | 9 | 10 | 11 | 12 | 13 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 17 | 18 | 19 | 20 | 21 | 20 | 21 | 22 | 23 | 24 | 25 | 24 | 25 | 26 | 27 | 28 | 29 | 28 | 29 | 31 | 31 | 32 | 1 |

P(S|k, e(Ri))

## Page 39
0 XOR Function
E(RO):00000000000000000000000000000000000000000000000000000000000000 K1: 000110110000001011101111111111111000111000001110010
Operation: K1 ⊕ E(RO)
0001101100000010111011111111111110001110000011100010
# same as K1 since R0=0

## Page 40
Substitution (Using S- Boxes)
Input: 48 bits from F(R1, K1): 000110 110000 001011 101111 111111 000111 000001 110010 S1(000110) S2(110000) S3(001011) S4(101111) S5(111111) S6(000111) S7(000001) S8(110010)
## Process:
- Divide into 8 groups of 6 bits
- Each 6-bit group→ pass through its S-box (S1 to S8)
- Each S-box gives 4 bits
- Total output = 32 bits
Output (after S- boxes): 0001 0101 0100 1000 0011 0010 1101 0110 # 32 bits

[Image Description: Diagram of the S-box rule. A 6-bit input, bits 1 and 6 determine the row, bits 2-5 determine the column. A table entry is selected and output as 4 bits.]

## Page 41
Substitution Boxes S-Boxes

| Box | Row | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0 | 14 | 4 | 13 | 1 | 2 | 15 | 11 | 8 | 3 | 10 | 6 | 12 | 5 | 9 | 0 | 7 |
| | 1 | 0 | 15 | 7 | 4 | 14 | 2 | 13 | 1 | 10 | 6 | 12 | 11 | 9 | 5 | 3 | 8 |
| | 2 | 4 | 1 | 14 | 8 | 13 | 6 | 2 | 11 | 15 | 12 | 9 | 7 | 3 | 10 | 5 | 0 |
| | 3 | 15 | 12 | 8 | 2 | 4 | 9 | 1 | 7 | 5 | 11 | 3 | 14 | 10 | 0 | 6 | 13 |
| S2 | 0 | 15 | 1 | 8 | 14 | 6 | 11 | 3 | 4 | 9 | 7 | 2 | 13 | 12 | 0 | 5 | 10 |
| | 1 | 3 | 13 | 4 | 7 | 15 | 2 | 8 | 14 | 12 | 0 | 1 | 10 | 6 | 9 | 11 | 5 |
| | 2 | 0 | 14 | 7 | 11 | 10 | 4 | 13 | 1 | 5 | 8 | 12 | 6 | 9 | 3 | 2 | 15 |
| | 3 | 13 | 8 | 10 | 1 | 3 | 15 | 4 | 2 | 11 | 6 | 7 | 12 | 0 | 5 | 14 | 9 |
| S3 | 0 | 10 | 0 | 9 | 14 | 6 | 3 | 15 | 5 | 1 | 13 | 12 | 7 | 11 | 4 | 2 | 8 |
| | 1 | 13 | 7 | 0 | 9 | 3 | 4 | 6 | 10 | 2 | 8 | 5 | 14 | 12 | 11 | 15 | 1 |
| | 2 | 13 | 6 | 4 | 9 | 8 | 15 | 3 | 0 | 11 | 1 | 2 | 12 | 5 | 10 | 14 | 7 |
| | 3 | 1 | 10 | 13 | 0 | 6 | 9 | 8 | 7 | 4 | 15 | 14 | 3 | 11 | 5 | 2 | 12 |
| S4 | 0 | 7 | 13 | 14 | 3 | 0 | 6 | 9 | 10 | 1 | 2 | 8 | 5 | 11 | 12 | 4 | 15 |
| | 1 | 13 | 8 | 11 | 5 | 6 | 15 | 0 | 3 | 4 | 7 | 2 | 12 | 1 | 10 | 14 | 9 |
| | 2 | 10 | 6 | 9 | 0 | 12 | 11 | 7 | 13 | 15 | 1 | 3 | 14 | 5 | 2 | 8 | 4 |
| | 3 | 3 | 15 | 0 | 6 | 10 | 1 | 13 | 8 | 9 | 4 | 5 | 11 | 12 | 7 | 2 | 14 |
| S5 | 0 | 2 | 12 | 4 | 1 | 7 | 10 | 11 | 6 | 8 | 5 | 3 | 15 | 13 | 0 | 14 | 9 |
| | 1 | 14 | 11 | 2 | 12 | 4 | 7 | 13 | 1 | 5 | 0 | 15 | 10 | 3 | 9 | 8 | 6 |
| | 2 | 4 | 2 | 1 | 11 | 10 | 13 | 7 | 8 | 15 | 9 | 12 | 5 | 6 | 3 | 0 | 14 |
| | 3 | 11 | 8 | 12 | 7 | 1 | 14 | 2 | 13 | 6 | 15 | 0 | 9 | 10 | 4 | 5 | 3 |
| S6 | 0 | 12 | 1 | 10 | 15 | 9 | 2 | 6 | 8 | 0 | 13 | 3 | 4 | 14 | 7 | 5 | 11 |
| | 1 | 10 | 15 | 4 | 2 | 7 | 12 | 9 | 5 | 6 | 1 | 13 | 14 | 0 | 11 | 3 | 8 |
| | 2 | 9 | 14 | 15 | 5 | 2 | 8 | 12 | 3 | 7 | 0 | 4 | 10 | 1 | 13 | 11 | 6 |
| | 3 | 4 | 3 | 2 | 12 | 9 | 5 | 15 | 10 | 11 | 14 | 1 | 7 | 6 | 0 | 8 | 13 |
| S7 | 0 | 4 | 11 | 2 | 14 | 15 | 0 | 8 | 13 | 3 | 12 | 9 | 7 | 5 | 10 | 6 | 1 |
| | 1 | 13 | 0 | 11 | 7 | 4 | 9 | 1 | 10 | 14 | 3 | 5 | 12 | 2 | 15 | 8 | 6 |
| | 2 | 1 | 4 | 11 | 13 | 12 | 3 | 7 | 14 | 10 | 15 | 6 | 8 | 0 | 5 | 9 | 2 |
| | 3 | 6 | 11 | 13 | 8 | 1 | 4 | 10 | 7 | 9 | 5 | 0 | 15 | 14 | 2 | 3 | 12 |
| S8 | 0 | 13 | 2 | 8 | 4 | 6 | 15 | 11 | 1 | 10 | 9 | 3 | 14 | 5 | 0 | 12 | 7 |
| | 1 | 1 | 15 | 13 | 8 | 10 | 3 | 7 | 4 | 12 | 5 | 6 | 11 | 0 | 14 | 9 | 2 |
| | 2 | 7 | 11 | 4 | 1 | 9 | 12 | 14 | 2 | 0 | 6 | 10 | 13 | 15 | 3 | 5 | 8 |
| | 3 | 2 | 1 | 14 | 7 | 4 | 10 | 8 | 13 | 15 | 12 | 9 | 0 | 3 | 5 | 6 | 11 |

## Page 42
1. P-box Permutation
Input: 32 bits from S- box output 00010101010010000011001011010110
Process:
- Apply P-box (fixed permutation table) - Rearrange the 32 bits into new order
Output (P- box result): 00100010001100110100000011110011 # 32 bits
\(F(R_{i - 1},K_{i}) = P(S(K_{i}\oplus E(R_{i - 1}))\)

| P-Box Permutation | | | | | | | |
|---|---|---|---|---|---|---|---|
| 16 | 7 | 20 | 21 | 29 | 12 | 28 | 17 |
| 1 | 15 | 23 | 26 | 5 | 18 | 31 | 10 |
| 2 | 8 | 24 | 14 | 32 | 27 | 3 | 9 |
| 19 | 13 | 30 | 6 | 22 | 11 | 4 | 25 |

## Page 43
Apply ⊕ on L₀ & F(R₀, K₁)

[Image Description: Diagram of Round 1 showing L and R inputs, F(K,R) block, XOR operation, and K1 key input. A blue arrow points to the XOR operation.]

\[
\begin{align*}
L_0 &= 00000001\ 00000000\ 00000000\ 00000001 \\
P(S(K_1 \oplus E(R_0)) &= 00100010\ 00110011\ 01000000\ 11110011
\end{align*}
\]
\[
R_1 = L_0 \oplus P(S(K_1 \oplus E(R_0))) = 00100011\ 00110011\ 01000000\ 11110010
\]

## Page 44
Round 1 Output
\[
\begin{align*}
L_1 &= R_0 = \\
R_1 &= L_0 \oplus P(S(K_1 \oplus E(R_0))) = 00100011 \quad 00110011 \quad 01000000 \quad 11110010
\end{align*}
\]
ROUND 1 of DES completed

## Page 45
[Image Description: Two diagrams side by side. Left: General structure of DES. 64-bit plaintext goes through Initial permutation, 16 Rounds, Final permutation to produce 64-bit ciphertext. Right: DES Workflow (Feistel network) showing Plaintext block split into L and R, going through Round 1, Round 2, ..., Round n, and combining into Ciphertext block.]

## Page 46
Finalization
After all 16 rounds, DES performs:
Final Swap: Swap the left and right halves one last time (so \(\mathrm{R}_{16}\) and \(\mathrm{L}_{16}\) are switched).
Final Permutation (FP): Apply a fixed bit permutation (inverse of the Initial Permutation applied at the start).

[Image Description: Table showing "Final Permutation" with 8 rows and 8 columns of numbers (40, 08, 48, 16, 56, 24, 64, 32, etc.).]

## Page 47
[Image Description: A complete trace of a DES encryption.
Plaintext: 123456ABCD132536
After initial permutation: 14A7D67818CA18AD
After splitting: L0=14A7D678 R0=18CA18AD

| Round | Left | Right | Round Key |
|---|---|---|---|
| Round 1 | 18CA18AD | 5A78E394 | 194CD072DE8C |
| Round 2 | 5A78E394 | 4A1210F6 | 4568581ABCCE |
| Round 3 | 4A1210F6 | B8089591 | 06EDA4ACF5B5 |
| Round 4 | B8089591 | 236779C2 | DA2D032B6EE3 |
| Round 5 | 236779C2 | A15A4B87 | 69A629FEC913 |
| Round 6 | A15A4B87 | 2E8F9C65 | C1948E87475E |
| Round 7 | 2E8F9C65 | A9FC20A3 | 708AD2DDB3C0 |
| Round 8 | A9FC20A3 | 308BEE97 | 34F822F0C66D |
| Round 9 | 308BEE97 | 10AF9D37 | 84BB4473DCCC |
| Round 10 | 10AF9D37 | 6CA6CB20 | 02765708B5BF |
| Round 11 | 6CA6CB20 | FF3C485F | 6D5560AF7CA5 |
| Round 12 | FF3C485F | 22A5963B | C2C1E96A4BF3 |
| Round 13 | 22A5963B | 387C2DAA | 99C31397C91F |
| Round 14 | 387C2DAA | BD2D2AB | 251B8BC717D0 |
| Round 15 | BD2D2AB | CF26B472 | 3330C5D9A36D |
| Round 16 | 19BA9212 | CF26B472 | 181C5D75C66D |

After combination: 19BA9212CF26B472
Ciphertext: C0B7A8D05F3A829C (after final permutation) ]