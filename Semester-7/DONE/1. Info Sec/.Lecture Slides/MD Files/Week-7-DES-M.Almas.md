# Week-7-DES-M.Almas.pdf

## Page 1
Data Encryption Standard (DES) Symmetric-Key Block Cipher

## Page 2
1. Ancient Times
- Caesar Cipher - Simple substitution methods - Mainly manual/paper-based, not computers
2. 15th-16th Century
- Vigener Cipher - Polyalphabetic substitution - Still manual, not computer-based. - Developed to make frequency analysis harder
3. 19th-20th Century onwards
- Frequency analysis - Systematic cryptanalysis - The need for complex cryptographic methods
4. 1970s
- Computer-based cryptography - DES standardized in ~1977

## Page 3
# INTRODUCTION
The Data Encryption Standard (DES) is a symmetric-key block cipher published by the National Institute of Standards and Technology (NIST).

## Page 4
DES BASICS
- Block cipher: Works on 64-bit blocks.
- Key size: 64-bit input key (56 effective bits, 8 parity bits).
- Structure: Based on Feistel network (16 rounds).
- Operations used: Permutations, XOR, shifts.
- Input/Output: 64-bit plaintext to 64-bit ciphertext.
- Security: Was strong in ~1970s but now considered weak due to small key size

[Image Description: A block diagram showing a yellow rectangle labeled "DES cipher". An arrow labeled "64-bit plaintext" points down into it. An arrow labeled "56-bit key" points left into it. An arrow labeled "64-bit ciphertext" points down out of it.]

## Page 5
DES is a block cipher, as shown in Figure.
<center>Encryption and decryption with DES</center>

[Image Description: A diagram showing two yellow blocks. The left block is labeled "Encryption" and "DES cipher". The right block is labeled "Decryption" and "DES reverse cipher". A red double-headed arrow labeled "56-bit key" connects the two blocks. On the left, an arrow labeled "64-bit plaintext" points down into the encryption block, and an arrow labeled "64-bit ciphertext" points down out of it. On the right, an arrow labeled "64-bit ciphertext" points up into the decryption block, and an arrow labeled "64-bit plaintext" points up out of it.]

## Page 6
64-bit plaintext

[Image Description: A block diagram of the DES encryption process. An arrow labeled "64-bit plaintext" enters from the top. It goes into a yellow block labeled "Initial permutation". Then it enters a grey area containing 16 rounds (Round 1, Round 2, ..., Round 16). The output of the rounds goes into a yellow block labeled "Final permutation", and an arrow points down out of it. On the right side, there is an orange vertical block labeled "Round-key generator". It receives an arrow labeled "56-bit cipher key" from the right. It outputs 16 arrows pointing left, labeled K1 to K16, each marked "48-bit", which feed into the respective rounds.]

## Page 7
Expansion Permutation (E)
• 32 bits to 48 bits
• XOR with Round Key (K1)
• 48 bits @ 48-bit K1
• S-Boxes (S1–S8)
• 48 bits to 32 bits
• Permutation (P)
• 32 bits to 32 bits
• XOR with L0
• Produces R1
• Swap
• L1 = R0

[Image Description: A detailed diagram of the Feistel network in DES. The input goes into an "Initial permutation". The output is split into two 32-bit halves, L0 and R0. R0 is fed into a function block 'f', which also takes a round key K1. The output of 'f' is XORed with L0 (represented by a plus sign in a circle). The result is R1. L1 is simply R0. This process repeats for 16 rounds, with keys K1, K2, ..., K16. The final preoutput is L16 = R15 and R16 = L15 + f(R15, K16). The final output goes through an "Inverse initial perm" to produce the final output.]

## Page 8
Toy example of Feistel structure in DES (simplified, not the full process)

## Page 9
DES Workflow

[Image Description: A block diagram showing the general Feistel structure. A "Plaintext block (Divide into two halves, L and R)" is split into L and R. For each round (Round 1, Round 2, ..., Round n), the R half goes into an oval labeled "F(K,R)" along with a round key (K1, K2, ..., Kn). The output is XORed with the L half. The halves are then swapped for the next round. After the final round, the left and right halves are combined into a "Ciphertext block".]

## Page 10
Toy Example
Consider the following small setup.
Block size: 8 bits (split into 4 + 4 bits). Rounds: 2 rounds (instead of 16). Keys: K1 and K2, each 4 bits. f function: Just XOR with the key (very simple).

[Image Description: The same detailed Feistel network diagram from Page 7, showing Initial Permutation, 16 rounds (L0, R0 to L15, R15), K1 to K16, and Inverse Initial Permutation.]

## Page 11
Toy Example
Example: Encrypting letter "A" "A" in ASCII = 01000001 (8 bits). Split into two halves: \(\mathbf{L0} = \mathbf{0100}\) (left 4 bits = "4" in decimal) \(\mathbf{R0} = \mathbf{0001}\) (right 4 bits = "1" in decimal)

[Image Description: The same detailed Feistel network diagram from Page 7.]

## Page 12
Toy Example
- Round 1 (with K1 = 1111)
- L1 = R0 = 0001
- R1 = LO ⊕ f(R0, K1)
- f(R0, K1) = R0 ⊕ K1 = 0001 ⊕ 1111 = 1110
- R1 = 0100 ⊕ 1110 = 1010
- Output of Round 1: (L1, R1) = (0001, 1010)

[Image Description: The same detailed Feistel network diagram from Page 7.]

## Page 13
Toy Example
Round 2 (with \(\mathbf{K}2 = 0011\) ) L2 = R1 = 1010 R2 = L1 \(\oplus\) f(R1, K2) f(R1, K2) = R1 \(\oplus\) K2 = 1010 \(\oplus\) 0011 = 1001 R2 = 0001 \(\oplus\) 1001 = 1000 Output of Round 2: (L2, R2) = (1010, 1000)

[Image Description: The same detailed Feistel network diagram from Page 7.]

## Page 14
Toy Example
- Pre-output (swap halves)- Swap L2 and R2 to (1000, 1010)
- Ciphertext (final output)
- Combine: (this is the encrypted form of "A" in our toy example cipher). 10001010 which is 138 and in symbol its \(\hat{S}\) , but in Hex its 8A

[Image Description: The same detailed Feistel network diagram from Page 7.]

## Page 15
In DES, the sender and receiver share only the main secret key. The ciphertext is sent, and each side independently generates the round subkeys from that key

## Page 16
How Decryption works?

[Image Description: The same detailed Feistel network diagram from Page 7.]

## Page 17
Decryption Ciphertext (after the encryption’s final swap): (L0, R0) = (1000, 1010) Round 1 (use K2 = 0011):
- L1’=R0’=1010
- f(R0’,K2)=1010⊕0011=1001
- R1’=L0’⊕f=1000⊕1001=0001
- Output: (1010, 0001)
Round 2 (use K1 = 1111):
- L2’=R1’=0001
- f(R1’,K1)= 0001⊕ 1111 = 1110
- R2’=L1’⊕f = 1010⊕1110 = 0100
- Output: (0001, 0100)
Final swap (inverse of encryption’s pre-output swap): (0100, 0001) → 01000001 => ASCII ‘A’

[Image Description: The same detailed Feistel network diagram from Page 7, slightly larger.]

## Page 18
Now let's try one full round of 64-bit one block (DES Block)

## Page 19
## Continue

[Image Description 1: A title slide with a blue gradient background and the text "DES" in white.]

[Image Description 2: A block diagram of DES encryption and decryption. Initial permutation -> 16 Rounds -> Final permutation. A Round-key generator takes a 56-bit cipher key to output 48-bit keys K1 to K16.]

## Page 20
# DES STRUCTURE
The encryption process is made of two permutations (P-boxes), which we call initial and final permutations, and sixteen Feistel rounds.

## Page 21
Continue
Initial and final permutation tables

| Initial Permutation | | | | | | | | Final Permutation | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 58 | 50 | 42 | 34 | 26 | 18 | 10 | 02 | 40 | 08 | 48 | 16 | 56 | 24 | 64 | 32 |
| 60 | 52 | 44 | 36 | 28 | 20 | 12 | 04 | 39 | 07 | 47 | 15 | 55 | 23 | 63 | 31 |
| 62 | 54 | 46 | 38 | 30 | 22 | 14 | 06 | 38 | 06 | 46 | 14 | 54 | 22 | 62 | 30 |
| 64 | 56 | 48 | 40 | 32 | 24 | 16 | 08 | 37 | 05 | 45 | 13 | 53 | 21 | 61 | 29 |
| 57 | 49 | 41 | 33 | 25 | 17 | 09 | 01 | 36 | 04 | 44 | 12 | 52 | 20 | 60 | 28 |
| 59 | 51 | 43 | 35 | 27 | 19 | 11 | 03 | 35 | 03 | 43 | 11 | 51 | 19 | 59 | 27 |
| 61 | 53 | 45 | 37 | 29 | 21 | 13 | 05 | 34 | 02 | 42 | 10 | 50 | 18 | 58 | 26 |
| 63 | 55 | 47 | 39 | 31 | 23 | 15 | 07 | 33 | 01 | 41 | 09 | 49 | 17 | 57 | 25 |

**How to read this table?**
The 58th bit of input x will be the first bit of output IP(x), the 50th bit of x is the second bit of IP(x), etc.
The initial and final permutations are straight P-boxes that are inverses of each other. They have no cryptography significance in DES.

[Image Description: A block diagram of DES focusing on the Round-key generator. It shows the data path going through Initial Permutation, Rounds 1-16, and Final Permutation. The Round-key generator is highlighted, showing it takes a key and outputs K1 to K16.]

## Page 22
58 50 42 34 26 18 10 02 60 52 44 36 28 20 12 04 62 54 46 38 30 22 14 06 64 56 48 40 32 24 16 08 57 49 41 33 25 17 09 01 59 51 43 35 27 19 11 03 61 53 45 37 29 21 13 05 63 55 47 39 31 23 15 07
A = 01000001 00000000 00000000 00000000 00000000 00000000 00000000000000000000000000000000000000000000000000000000000000

## Page 23
DES input and IP

[Image Description: Two diagrams side by side. Left: A detailed Feistel round showing L0, R0, K1, f function, and XOR, producing L1 and R1. Right: General DES structure block diagram. A green arrow points from the round diagram to the "Round 1" block in the general structure diagram.]

LO = 00000001 00000000 00000000 00000001
RO = 00000000 00000000 00000000 00000000

## Page 24
64 Bit Key to 48- bit rounded key
Start with Key: 64 bits
1. Remove 8 parity bits 56 bits picked using PC-1
2. Split into two halves \((C_{0^{\prime}}, D_{0})\) , each 28 bits
3. Left shift by x bits for each Round (Shifting table)
4. Apply PC-2 (pick 48 bits) K1

[Image Description: A diagram showing the key schedule. "Key with parity bits (64 bits)" goes into a yellow block "PC-1", outputting "Cipher key (56 bits)". This splits into two 28-bit halves. Each half goes into a "Shift left" block. The outputs go into a yellow block "Compression P-box", which outputs "Round key 1 (48 bits)". This process repeats for 16 rounds, producing Round keys 1 through 16.]

## Page 25
K = 00010011 00110100 01010111 01111001 10011011 10111100 11011111 11110001
we get the 56-bit permutation
K+ = 1111000 0110011 0010101 0101111 0101010 1011001 1001111 0001111

Next, split this key into left and right halves, \(C_0\) and \(D_0\), where each half has 28 bits.
**Example:** From the permuted key K+, we get
\(C_0\) = 1111000 0110011 0010101 0101111
\(D_0\) = 0101010 1011001 1001111 0001111

[Image Description: Two tables. Top: "(a) Input Key" showing an 8x8 grid numbered 1 to 64. Bottom: "(b) Permuted Choice One (PC-1)" showing an 8x7 grid with specific bit positions (57, 49, 41, 33, 25, 17, 9, etc.).]

## Page 26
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

## Page 27
We now form the keys \(K_n\), for 1 ≤ n ≤ 16, by applying the following permutation table to each of the concatenated pairs \(C_n D_n\).
Each pair has 56 bits, but PC- 2 only uses 48 of these, Therefore, the first bit of \(\kappa_n\) is the 14th bit of \(C_n D_n\), the second bit the 17th, and so on, ending with the 48th bit of \(\kappa_n\) being the 32th bit of \(C_n D_n\).
\(C_1D_1 = 1110000 1100110 0101010 1011111 1010101 0110011 0011110 0011110\)
\(K_1 = 000110 110000 001011 101111 111111 000111 000001 110010\)
Now, we have a \(K_1 = > 48\) bit key for Round 1 Do the same for \(K_n\), for 1 ≤ n ≤ 16

| 14 | 17 | 11 | 24 | 1 | 5 | 3 | 28 | 15 | 6 | 21 | 10 | 23 | 19 | 12 | 4 | 26 | 8 | 16 | 7 | 27 | 20 | 13 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41 | 52 | 31 | 37 | 47 | 55 | 30 | 40 | 51 | 45 | 33 | 48 | 44 | 49 | 39 | 56 | 34 | 53 | 46 | 42 | 50 | 36 | 29 | 32 |

## Page 28
## A DES Round
L0 = 00000001 00000000 00000000 00000001
R0 = 00000000 00000000 00000000 00000000
\(K_i = 000110 110000 001011 101111 111111 000111 000001 110010\)

[Image Description: A block diagram of a single DES round. 32-bit \(L_{i-1}\) and \(R_{i-1}\) are the inputs. A "Round" block contains a "Mixer" and a "Swapper". The \(R_{i-1}\) goes into \(f(R_{i-1}, K_i)\) and the output is XORed with \(L_{i-1}\). The result is \(R_i\). \(L_i\) is the original \(R_{i-1}\).]

\(L_i = R_{i-1}\)
\(R_i = L_{i-1} \oplus f(R_{i-1}, K_i)\)
\(F(R_{i-1}, K_i) = P(S(F(K_i), E(R_{i-1}))\)

## Page 29
E-Box Table: From 32 bit to 48 bit

[Image Description: A diagram showing the E-box expansion. A 32-bit input is divided into 8 blocks of 4 bits. These are expanded into 8 blocks of 6 bits (48 bits total) by duplicating the outer bits of each 4-bit block. The diagram shows lines connecting the input bits to the output bits to illustrate the expansion.]

| 32 | 1 | 2 | 3 | 4 | 5 | 4 | 5 | 6 | 7 | 8 | 9 | 8 | 9 | 10 | 11 | 12 | 13 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 17 | 18 | 19 | 20 | 21 | 20 | 21 | 22 | 23 | 24 | 25 | 24 | 25 | 26 | 27 | 28 | 29 | 28 | 29 | 31 | 31 | 32 | 1 |

Input (RO): 000000000000000000000000000000000000000000000000000000000000

## Page 30
Step 4: XOR Function
E(R0):0000000000000000000000000000000000000000000000000000000000000 K1: 00011011000000101110111111111111100011000001110010
Operation: XOR (E(R0) ⊕ K1) 000110110000001011101111111111111000111000001110010
# same as K1 since R0=0

## Page 31
S-Box

[Image Description: A diagram of Round 1. It shows L and R inputs. R goes into F(K,R) along with K1. The output is XORed with L. A blue arrow points to the XOR operation.]

\(L_i = R_{i-1}\)
\(R_i = L_{i-1} \oplus f(R_{i-1}, K_i)\)

## Page 32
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

## Page 33
S- Boxes
Input: 48 bits from \(\mathrm{F}(\mathrm{R}_{1}, \mathrm{K}_{1})\) : 000110 110000 001011 101111 111111 000111 000001 110010
## Process:
- Divide into 8 groups of 6 bits
- Each 6-bit group - pass through its S-box (S1 to S8)
- Each S-box gives 4 bits
- Total output = 32 bits
Example Output (after S- boxes): 0101 1100 1000 0010 1011 0101 1001 0111 # 32 bits

[Image Description: Diagram of the "S-box rule". Shows a 6-bit input (bit 1 to bit 6). Bit 1 and bit 6 are used to determine the row of the S-box table. Bits 2, 3, 4, and 5 are used to determine the column. The intersection gives a 4-bit table entry, which is the output (bit 1 to bit 4).]

## Page 34
Step 6: P- box Permutation
Input: 32 bits from S- box output 01011100100000101011010110010111
Process:
- Apply P-box (fixed permutation table) - Rearrange the 32 bits into new order
Output (P- box result): 0010001101001010101010010110111000 # 32 bits
f(R,K)=P(S- box output)

| P-Box Permutation | | | | | | | |
|---|---|---|---|---|---|---|---|
| 16 | 7 | 20 | 21 | 29 | 12 | 28 | 17 |
| 1 | 15 | 23 | 26 | 5 | 18 | 31 | 10 |
| 2 | 8 | 24 | 14 | 32 | 27 | 3 | 9 |
| 19 | 13 | 30 | 6 | 22 | 11 | 4 | 25 |

## Page 35
Apply XOR on L<sub>i-1</sub> & P(S(F(K<sub>i</sub>, E(R<sub>i-1</sub>)))

[Image Description: Diagram of Round 1 showing L and R inputs, F(K,R) block, XOR operation, and K1 key input. A blue arrow points to the XOR operation.]

\(L_i = R_{i-1}\)
\(R_i = L_{i-1} \oplus f(R_{i-1}, K_i)\)

## Page 36
Step 7: Combine (L1, R1)
Input:
L0: 000000010000000000000000000000001 # 32 bits
R0: 00000000000000000000000000000000000000000000000000000000000000 # 32 bits
f(R0, K1): 001000110100101010101001101110000 # 32 bits (from Step 6)
Process:
- L1 = R0
- R1 = L0 ⊕ f(R0, K1)
Output:
L1: 00000000000000000000000000000000000000000000000000000000000000
R1: 001000110100101010101001101110011001

## Page 37
ROUND 1 of DES completed

## Page 38
Finalization
after all 16 rounds, DES performs:
Final Swap: Swap the left and right halves one last time (so \(\mathrm{R}_{16}\) and \(\mathrm{L}_{16}\) are switched).
Final Permutation (FP): Apply a fixed bit permutation (inverse of the Initial Permutation applied at the start).

[Image Description: Table showing "Final Permutation" with 8 rows and 8 columns of numbers (40, 08, 48, 16, 56, 24, 64, 32, etc.).]

## Page 39
64-bit data block | 56 effective key bits | 16 round keys of 48 bits

## KEY SCHEDULE
## DATA PATH / FEISTEL ROUNDS
64- bit key = 56 key bits + 8 parity bits
PC1: 64 - 56 bits (permuta + discard parity) Discard positions 8, 16, 24, 32, 40, 48, 56, 64
Split: C0 (28 bits) | D0 (28 bits)
Rotate C and D separately carry both 28- bit halves downwards
Round 1: rotate left by 1 C1 (28) | D1 (28) = 56 bits
Round 2: rotate left by 1 C2 (28) | D2 (28) = 56 bits
Round 3: rotate left by 2 C3 (28) | D3 (28) = 56 bits
Round 4: rotate left by 2 C4 (28) | D4 (28) = 56 bits
Round 5: rotate left by 2 C5 (28) | D5 (28) = 56 bits
Round 6: rotate left by 2 C6 (28) | D6 (28) = 56 bits
Round 7: rotate left by 2 C7 (28) | D7 (28) = 56 bits
Round 8: rotate left by 2 C8 (28) | D8 (28) = 56 bits
Round 9: rotate left by 1 C9 (28) | D9 (28) = 56 bits
Round 10: rotate left by 2 C10 (28) | D10 (28) = 56 bits
Round 11: rotate left by 2 C11 (28) | D11 (28) = 56 bits
Round 12: rotate left by 2 C12 (28) | D12 (28) = 56 bits
Round 13: rotate left by 2 C13 (28) | D13 (28) = 56 bits
Round 14: rotate left by 2 C14 (28) | D14 (28) = 56 bits
Round 15: rotate left by 2 C15 (28) | D15 (28) = 56 bits
Round 16: rotate left by 1 C16 (28) | D16 (28) = 56 bits
Round 17: rotate left by 1 C17 (28) | D17 (28) = 56 bits

DATA PATH / FEISTEL ROUNDS
64- bit plaintext
Initial permutation P: 64 - 64 bits Split into L0 (32 bits) and R0 (32 bits)
For every round it: L = R(1- 1): R = L(1- 1) = R(R(1- 1), K) In each row, the function f reads the previous right half only.
(Note: Followed by a long, garbled string of repetitive "RO" sequences which appears to be a rendering artifact)

## Page 40
KEY RULES
PC-1 is applied once. PC-2 is applied in every round.
PC-2 selects 48 bits; C and D stay 28 bits each.
The next rotation uses Ci and Di, never Ki.
One-bit shifts: rounds 1, 2, 9, 16; all others: two.
|| = concatenate @ = bitwise XOR

[Image Description: A chart showing "After round 16: swap halves -> R16 || L16 (64 bits)" and "Final permutation IP^-1 -> 64-bit ciphertext".]

S-BOX RULE - identical procedure in all 16 rounds
Split the 48-bit XOR result into B1 ... B8 (6 bits each). Feed Bj into its own fixed table Sj.
For b1 b2 b3 b4 b5 b6: row = binary b1b6 (0-3); column = binary b2b3b4b5 (0-15).
Encode each lookup value as 4 bits; concatenate S1(B1) ... S8(B8) -> 32 bits, then apply P.
Example: S1 input 011011 -> row 01 = 1, column 1101 = 13 -> value 5 -> output 0101.

FIXED BIT-SELECTION TABLES
Read each table row by row; entries are input positions, numbered from 1 at the leftmost bit.

PC-1 • 64 -> 56
57 49 41 33 25 17 9
1 58 50 42 34 26 18
10 2 59 51 43 35 27
19 11 3 60 52 44 36
63 55 47 39 31 23 15
7 62 54 46 38 30 22
14 6 61 53 45 37 29
21 13 5 28 20 12 4

PC-2 • 56 -> 48
14 17 11 24 1 5
3 28 15 6 21 10
23 19 12 4 26 8
16 7 27 20 13 2
41 52 31 37 47 55
30 40 51 45 33 48
44 49 39 56 34 53
46 42 50 36 29 32

Expansion E • 32 -> 48
32 1 2 3 4 5
4 5 6 7 8 9
8 9 10 11 12 13
12 13 14 15 16 17
16 17 18 19 20 21
20 21 22 23 24 25
24 25 26 27 28 29
28 29 30 31 32 1

Permutation P • 32 -> 32
16 7 20 21
29 12 28 17
1 15 23 26
5 18 31 10
2 8 24 14
32 27 3 9
19 13 30 6
22 11 4 25

Same fixed E, P and S-box tables in every round; only the data and round key change.
Decryption: use the same structure with subkeys in reverse order (K16, K15, ..., K1).
Source: NIST FIPS PUB 46-3, DES specification pp. 8-21. Redrawn educational reference.

## Page 41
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