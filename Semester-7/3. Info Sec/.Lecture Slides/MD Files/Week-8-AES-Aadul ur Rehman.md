# Week-8-AES-Aadul ur Rehman.pdf

## Page 1
Advanced encryption standard

## Page 2
Claude Shannon's legendary principles (1949)
Proposed two principles for designing secure ciphers:
## Confusion:
Confusion: - Confusion hides the relationship between the key and the ciphertext. - The goal is to make it extremely difficult to figure out what key produced a given ciphertext.
## Diffusion:
Diffusion: - Diffusion spreads the influence of each plaintext bit across many ciphertext bits. - That way, changing one bit of plaintext drastically changes the ciphertext.

## Page 3
AES vs Old School

| Cipher Type | Example | Confusion Mechanism | Diffusion Mechanism | Security Strength | Cryptanalysis Technique |
|---|---|---|---|---|---|
| Classical Ciphers | Caesar, Vigenère | Substitution only (simple alphabet shifts) | None or Minimal (maybe transposition) | Weak, patterns remain visible | Brute Force, Frequency Analysis |
| DES (1977) | Feistel network | Nonlinear S-box substitution in each round | Bit permutations (P-box, expansion) across 16 rounds | Strong in design, but key size (56 bits) now too small | Differential Analysis (2^47 chosen plaintexts) |
| AES (2001) | 128,192, 256 | Byte substitution (S-box) in every round, strong nonlinear confusion | ShiftRows + MixColumns give very high diffusion across bytes | Very strong, large key sizes (128/192/256) + mathematically sound diffusion/confusion | ??? |

## Page 4
128-bit plaintext

[Image Description: Block diagram of AES structure. An arrow labeled "128-bit plaintext" enters from the top. It goes into a grey block "Pre-round transformation". Then it passes through "Round 1", "Round 2", ..., "Round \(N_r\) (slightly different)". The output goes to an arrow labeled "128-bit ciphertext". On the right, an orange vertical block "Key expansion" takes a "Cipher key (128, 192, or 256 bits)" and outputs round keys (128 bits) K0, K1, K2, ..., K_Nr to the corresponding blocks.]

<center>AES</center>
<center>Cipher key (128, 192, or 256 bits)</center>

| \(N_r\) | Key size |
|---|---|
| 10 | 128 |
| 12 | 192 |
| 14 | 256 |
Relationship between number of rounds and cipher key size

## Page 5
## Basics

## Page 6
1

[Image Description: Four diagrams showing data representations in AES. 
1. "Byte": A green box 'b' becomes a 1x8 matrix [b0 b1 b2 b3 b4 b5 b6 b7], which can be written as a column vector.
2. "Word": An orange box 'w' becomes a 1x4 matrix [b0 b1 b2 b3], written as a column vector.
3. "Block": A sequence of 16 bytes (b0 to b15) grouped into 4 words (green, white, green, white).
4. "State": A 4x4 matrix S showing elements s0,0 to s3,3, mapping to words [w0 w1 w2 w3].]

## Page 7
[Image Description: Diagram showing the mapping from a Block (b0 to b15) to a State matrix. An arrow points from the block to a box showing the formula \(s_{i \text{ mod } 4, i/4} \leftarrow \text{block}_i\). Below, the State matrix is shown with elements: s0,0=b0, s0,1=b4, s0,2=b8, s0,3=b12, s1,0=b1, etc. An arrow points down to another box showing the inverse mapping \(\text{block}_{i+4j} \leftarrow s_{i,j}\), leading to the original Block. On the right, a diagram shows the insertion and extraction flow (column-wise filling).]

## Page 8
00 04 12 14 12 04 12 00 00C 00 13 11 08 23 19 19
Text
Hexadecimal
00
04
12
14
12
04
00
13
11
08
23
19
00 12 00C 08
04 04 00 23
12 12 13 19
14 00 11 19
State

## Page 9
1. Key Size (bits) | Nk * 32 (bits) | Nr=Nk+6 |  |  |  |  |  |  |  |  |  |  |   |  |  |  |  |  |  |  |  |  |

## Page 10
Structure of one round

[Image Description: Block diagram of AES structure, identical to Page 4. A red box highlights the "Pre-round transformation" block.]

[Image Description: Table showing relationship between number of rounds (Nr) and cipher key size (10-128, 12-192, 14-256).]

## Page 11
Add Round Key

| FE | 63 | F2 | D4 |
|---|---|---|---|
| C9 | 7D | F2 | 82 |
| F2 | FA | 01 | C9 |
| D4 | 02 | 03 | 26 |
• State

| F2 | 19 | 28 | 57 |
|---|---|---|---|
| 77 | FA | D1 | 5C |
| 66 | DC | 29 | 00 |
| F3 | 21 | 41 | 6A |
• Round Key

| ? | ? | ? | ? |
|---|---|---|---|
| ? | ? | ? | ? |
| ? | ? | ? | ? |
| ? | ? | ? | ? |
• New State

## Page 12
Add Round Key

| FE | 63 | F2 | D4 |
|---|---|---|---|
| C9 | 7D | F2 | 82 |
| F2 | FA | 01 | C9 |
| D4 | 02 | 03 | 26 |
• State
FE ⊕ F2
FE = 11111110
F2 = 11110010
⊕
00001100
⊕

| F2 | 19 | 28 | 57 |
|---|---|---|---|
| 77 | FA | D1 | 5C |
| 66 | DC | 29 | 00 |
| F3 | 21 | 41 | 6A |
• Round Key
• New State

## Page 13
Add Round Key

| FE | 63 | F2 | D4 |
|---|---|---|---|
| C9 | 7D | F2 | 82 |
| F2 | FA | 01 | C9 |
| D4 | 02 | 03 | 26 |
• State

| F2 | 19 | 28 | 57 |
|---|---|---|---|
| 77 | FA | D1 | 5C |
| 66 | DC | 29 | 00 |
| F3 | 21 | 41 | 6A |
• Round Key

| 0C | ? | ? | ? |
|---|---|---|---|
| ? | ? | ? | ? |
| ? | ? | ? | ? |
| ? | ? | ? | ? |
• New State
FE F2
C9 77
F2 66
FE = 11111110
F2 = 11110010
@
00001100
C9 = 11001001
77 = 01110111
@
10111110
0C
M.A Khan and M.A. Rehman
D4 F3
D4 = 11010100
F3 = 11110011
@
00100111
27

## Page 14
Add Round Key

| FE | 63 | F2 | D4 |
|---|---|---|---|
| C9 | 7D | F2 | 82 |
| F2 | FA | 01 | C9 |
| D4 | 02 | 03 | 26 |
• State

| F2 | 19 | 28 | 57 |
|---|---|---|---|
| 77 | FA | D1 | 5C |
| 66 | DC | 29 | 00 |
| F3 | 21 | 41 | 6A |
• Round Key

| 0C | ? | ? | BE |
|---|---|---|---|
| ? | ? | ? | 94 |
| ? | ? | ? | 27 |
| ? | ? | ? | ? |
• New State
FE F2
C9 77
F2 66
FE = 11111110
C9 = 11001001
F2 = 11110010
77 = 01110111
@
@
00001100
10111110
0C
BE
M.A Khan and M.A. Rehman
F2 66
F2 = 11110010
66 = 01100110
@
10010100
94
M.A Khan and M.A. Rehman
D4 F3
D4 = 11010100
F3 = 11110011
@
00100111
27

## Page 15
Structure of one round

[Image Description: Block diagram of AES structure. The "Pre-round transformation" block is highlighted with a red border. A zoomed-in diagram on the right shows the steps within a "Round": State -> SubBytes -> State -> ShiftRows -> State -> MixColumns -> State -> AddRoundKey -> State. Note: "1. One AddRoundKey is applied before the first round. 2. The third transformation is missing in the last round."]

## Page 16
## SubBytes

## Page 17
SubBytes

[Image Description: Diagram showing the SubBytes operation. A State matrix element \(a_{16}\) is passed into a "SubBytes" box containing a "Table". The output is \(cd_{16}\), which goes into a new State matrix. The text \(b_{16}\) is also shown.]

## Page 18
0 1 2 3 4 5 6 7 8 9 A B C D E F

| 0 | 63 | 7C | 77 | 7B | F2 | 6B | 6F | C5 | 30 | 01 | 67 | 2B | FE | D7 | AB | 76 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CA | 82 | C9 | 7D | FA | 59 | 47 | F0 | AD | D4 | A2 | AF | 9C | A4 | 72 | C0 |
| 2 | B7 | FD | 93 | 26 | 36 | 3F | F7 | CC | 34 | A5 | E5 | F1 | 71 | D8 | 31 | 15 |
| 3 | 04 | C7 | 23 | C3 | 18 | 96 | 05 | 9A | 07 | 12 | 80 | E2 | EB | 27 | B2 | 75 |
| 4 | 09 | 83 | 2C | 1A | 1B | 6E | 5A | A0 | 52 | 3B | D6 | B3 | 29 | E3 | 2F | 84 |
| 5 | 53 | D1 | 00 | ED | 20 | FC | B1 | 5B | 6A | CB | BE | 39 | 4A | 4C | 58 | CF |
| 6 | D0 | EF | AA | FB | 43 | 4D | 33 | 85 | 45 | F9 | 02 | 7F | 50 | 3C | 9F | A8 |
| 7 | 51 | A3 | 40 | 8F | 92 | 9D | 38 | F5 | BC | B6 | DA | 21 | 10 | FF | F3 | D2 |
| 8 | CD | 0C | 13 | EC | 5F | 97 | 44 | 17 | C4 | A7 | 7E | 3D | 64 | 5D | 19 | 73 |
| 9 | 60 | 81 | 4F | DC | 22 | 2A | 90 | 88 | 46 | EE | B8 | 14 | DE | 5E | 0B | DB |
| A | E0 | 32 | 3A | 0A | 49 | 06 | 24 | 5C | C2 | D3 | AC | 62 | 91 | 95 | E4 | 79 |
| B | E7 | C8 | 37 | 6D | 8D | D5 | 4E | A9 | 6C | 56 | F4 | EA | 65 | 7A | AE | 08 |
| C | BA | 78 | 25 | 2E | 1C | A6 | B4 | C6 | E8 | DD | 74 | 1F | 4B | BD | 8B | 8A |
| D | 70 | 3E | B5 | 66 | 48 | 03 | F6 | 0E | 61 | 35 | 57 | B9 | 86 | C1 | 1D | 9E |
| E | E1 | F8 | 98 | 11 | 69 | D9 | 8E | 94 | 9B | 1E | 87 | E9 | CE | 55 | 28 | DF |
| F | 8C | A1 | 89 | 0D | BF | E6 | 42 | 68 | 41 | 99 | 2D | 0F | B0 | 54 | BB | 16 |

| 00 | 12 | 0C | 08 |
|---|---|---|---|
| 04 | 04 | 00 | 23 |
| 12 | 12 | 13 | 19 |
| 14 | 00 | 11 | 19 |
State

## Page 19
0 1 2 3 4 5 6 7 8 9 A B C D E F
0 63 7C 77 7B F2 6B 6F C5 30 01 67 2B FE D7 AB 76
1 CA 82 C9 7D FA 59 47 F0 AD D4 A2 AF 9C A4 72 C0
2 B7 FD 93 26 36 3F F7 CC 34 A5 E5 F1 71 D8 31 15
3 04 C7 23 C3 18 96 05 9A 07 12 80 E2 EB 27 B2 75
4 09 83 2C 1A 1B 6E 5A A0 52 3B D6 B3 29 E3 2F 84
5 53 D1 00 ED 20 FC B1 5B 6A CB BE 39 4A 4C 58 CF
6 D0 EF AA FB 43 4D 33 85 45 F9 02 7F 50 3C 9F A8
7 51 A3 40 8F 92 9D 38 F5 BC B6 DA 21 10 FF F3 D2
8 CD 0C 13 EC 5F 97 44 17 C4 A7 7E 3D 64 5D 19 73
9 60 81 4F DC 22 2A 90 88 46 EE B8 14 DE 5E 0B DB
A E0 32 3A 0A 49 06 24 5C C2 D3 AC 62 91 95 E4 79
B E7 C8 37 6D 8D D5 4E A9 6C 56 F4 EA 65 7A AE 08
C BA 78 25 2E 1C A6 B4 C6 E8 DD 74 1F 4B BD 8B 8A
D 70 3E B5 66 48 03 F6 0E 61 35 57 B9 86 C1 1D 9E
E E1 F8 98 11 69 D9 8E 94 9B 1E 87 E9 CE 55 28 DF
F 8C A1 89 0D BF E6 42 68 41 99 2D 0F B0 54 BB 16
00
12
0C
08
04
04
00
23
12
12
13
19
14
00
11
19
M.A Khan and M.A. Rehman
19

## Page 20
0 1 2 3 4 5 6 7 8 9 A B C D E F 0 63 7C 77 7B F2 6B 6F C5 30 01 67 2B FE D7 AB 76 1 CA 82 C9 7D FA 59 47 FD AD D4 A2 AF 9C A4 72 C0 2 B7 FD 93 26 36 3F F7 CC 34 A5 E5 F1 71 D8 31 15 3 04 C7 23 C3 18 96 05 9A 07 12 80 E2 EB 27 B2 75 4 09 83 2C 1A 1B 6E 5A A0 52 3B D6 B3 29 E3 2F 84 5 53 D1 00 ED 20 FC B1 5B 6A CB BE 39 4A 4C 58 CF 6 D0 EF AA FB 43 4D 33 85 45 F9 02 7F 50 3C 9F A8 7 51 A3 40 8F 92 9D 38 F5 BC B6 DA 21 10 FF F3 D2 8 CD 0C 13 EC 5F 97 44 17 C4 A7 7E 3D 64 5D 19 73 9 60 81 4F DC 22 2A 90 88 46 EE B8 14 DE 5E 0B DB A E0 32 3A 0A 49 06 24 5C C2 D3 AC 62 91 95 E4 79 B E7 C8 37 6D 8D D5 4E A9 6C 56 F4 EA 65 7A AE 08 C BA 78 25 2E 1C A6 B4 C6 E8 DD 74 1F 4B BD 8B 8A D 70 3E B5 66 48 03 F6 0E 61 35 57 B9 86 C1 1D 9E E E1 F8 98 11 69 D9 8E 94 9B 1E 87 E9 CE 55 28 DF F 8C A1 89 0D BF E6 42 68 41 99 2D 0F B0 54 BB 16

[Image Description: A zoomed-in view of the S-box table showing row 1, columns 0-15. The cell at row 1, column 2 (value C9) is highlighted with a red box. A red arrow points to an empty 4x4 matrix labeled "?" with "63 C9" placed in the top row. Below it, the number "20" is shown in a box.]

## Page 21
0 1 2 3 4 5 6 7 8 9 A B C D E F
0 63 7C 77 7B F2 6B 6F C5 30 01 67 2B FE D7 AB 76
1 CA 82 C9 7D FA 59 47 F0 AD D4 A2 AF 9C A4 72 C0
2 B7 FD 93 26 36 3F F7 CC 34 A5 E5 F1 71 D8 31 15
3 04 C7 23 C3 18 96 05 9A 07 12 80 E2 EB 27 B2 75
4 09 83 2C 1A 1B 6E 5A A0 52 3B D6 B3 29 E3 2F 84
5 53 D1 00 ED 20 FC B1 5B 6A CB BE 39 4A 4C 58 CF
6 D0 EF AA FB 43 4D 33 85 45 F9 02 7F 50 3C 9F A8
7 51 A3 40 8F 92 9D 38 F5 BC B6 DA 21 10 FF F3 D2
8 CD 0C 13 EC 5F 97 44 17 C4 A7 7E 3D 64 5D 19 73
9 60 81 4F DC 22 2A 90 88 46 EE B8 14 DE 5E 0B DB
A E0 32 3A 0A 49 06 24 5C C2 D3 AC 62 91 95 E4 79
B E7 C8 37 6D 8D D5 4E A9 6C 56 F4 EA 65 7A AE 08
C BA 78 25 2E 1C A6 B4 C6 E8 DD 74 1F 4B BD 8B 8A
D 70 3E B5 66 48 03 F6 0E 61 35 57 B9 86 C1 1D 9E
E E1 F8 98 11 69 D9 8E 94 9B 1E 87 E9 CE 55 28 DF
F 8C A1 89 0D BF E6 42 68 41 99 2D 0F B0 54 BB 16
00
12
0C
08
04
04
00
23
12
12
13
19
14
00
11
19
M.A Khan and M.A. Rehman
21

## Page 22
0 1 2 3 4 5 6 7 8 9 A B C D E F
0 63 7C 77 7B F2 6B 6F C5 30 01 67 2B FE D7 AB 76
1 CA 82 C9 7D FA 59 47 F0 AD D4 A2 AF 9C A4 72 C0
2 B7 FD 93 26 36 3F F7 CC 34 A5 E5 F1 71 D8 31 15
3 04 C7 23 C3 18 96 05 9A 07 12 80 E2 EB 27 B2 75
4 09 83 2C 1A 1B 6E 5A A0 52 3B D6 B3 29 E3 2F 84
5 53 D1 00 ED 20 FC B1 5B 6A CB BE 39 4A 4C 58 CF
6 D0 EF AA FB 43 4D 33 85 45 F9 02 7F 50 3C 9F A8
7 51 A3 40 8F 92 9D 38 F5 BC B6 DA 21 10 FF F3 D2
8 CD 0C 13 EC 5F 97 44 17 C4 A7 7E 3D 64 5D 19 73
9 60 81 4F DC 22 2A 90 88 46 EE B8 14 DE 5E 0B DB
A E0 32 3A 0A 49 06 24 5C C2 D3 AC 62 91 95 E4 79
B E7 C8 37 6D 8D D5 4E A9 6C 56 F4 EA 65 7A AE 08
C BA 78 25 2E 1C A6 B4 C6 E8 DD 74 1F 4B BD 8B 8A
D 70 3E B5 66 48 03 F6 0E 61 35 57 B9 86 C1 1D 9E
E E1 F8 98 11 69 D9 8E 94 9B 1E 87 E9 CE 55 28 DF
F 8C A1 89 0D BF E6 42 68 41 99 2D 0F B0 54 BB 16

| 00 | 12 | 0C | 08 |
|---|---|---|---|
| 04 | 04 | 00 | 23 |
| 12 | 12 | 13 | 19 |
| 14 | 00 | 11 | 19 |

## Page 23
0 1 2 3 4 5 6 7 8 9 A B C D E F

| 0 | 63 | 7C | 77 | 7B | F2 | 6B | 6F | C5 | 30 | 01 | 67 | 2B | FE | D7 | AB | 76 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CA | 82 | C9 | 7D | FA | 59 | 47 | F0 | AD | D4 | A2 | AF | 9C | A4 | 72 | C0 |
| 2 | B7 | FD | 93 | 26 | 36 | 3F | F7 | CC | 34 | A5 | E5 | F1 | 71 | D8 | 31 | 15 |
| 3 | 04 | C7 | 23 | C3 | 18 | 96 | 05 | 9A | 07 | 12 | 80 | E2 | EB | 27 | B2 | 75 |
| 4 | 09 | 83 | 2C | 1A | 1B | 6E | 5A | A0 | 52 | 3B | D6 | B3 | 29 | E3 | 2F | 84 |
| 5 | 53 | D1 | 00 | ED | 20 | FC | B1 | 5B | 6A | CB | BE | 39 | 4A | 4C | 58 | CF |
| 6 | D0 | EF | AA | FB | 43 | 4D | 33 | 85 | 45 | F9 | 02 | 7F | 50 | 3C | 9F | A8 |
| 7 | 51 | A3 | 40 | 8F | 92 | 9D | 38 | F5 | BC | B6 | DA | 21 | 10 | FF | F3 | D2 |
| 8 | CD | 0C | 13 | EC | 5F | 97 | 44 | 17 | C4 | A7 | 7E | 3D | 64 | 5D | 19 | 73 |
| 9 | 60 | 81 | 4F | DC | 22 | 2A | 90 | 88 | 46 | EE | B8 | 14 | DE | 5E | 0B | DB |
| A | E0 | 32 | 3A | 0A | 49 | 06 | 24 | 5C | C2 | D3 | AC | 62 | 91 | 95 | E4 | 79 |
| B | E7 | C8 | 37 | 6D | 8D | D5 | 4E | A9 | 6C | 56 | F4 | EA | 65 | 7A | AE | 08 |
| C | BA | 78 | 25 | 2E | 1C | A6 | B4 | C6 | E8 | DD | 74 | 1F | 4B | BD | 8B | 8A |
| D | 70 | 3E | B5 | 66 | 48 | 03 | F6 | 0E | 61 | 35 | 57 | B9 | 86 | C1 | 1D | 9E |
| E | E1 | F8 | 98 | 11 | 69 | D9 | 8E | 94 | 9B | 1E | 87 | E9 | CE | 55 | 28 | DF |
| F | 8C | A1 | 89 | 0D | BF | E6 | 42 | 68 | 41 | 99 | 2D | 0F | B0 | 54 | BB | 16 |

| 00 | 12 | 0C | 08 |
|---|---|---|---|
| 04 | 04 | 00 | 23 |
| 12 | 12 | 13 | 19 |
| 14 | 00 | 11 | 19 |

| 63 | C9 | FE | 30 |
|---|---|---|---|
| ? | ? | ? | ? |
| ? | ? | ? | ? |
| ? | ? | ? | 23 |
| ? | ? | ? | ? |

## Page 24
0 1 2 3 4 5 6 7 8 9 A B C D E F
63 7C 77 7B F2 6B 6F C5 30 01 67 2B FE D7 AB 76
1 CA 82 C9 7D FA 59 47 F0 AD D4 A2 AF 9C A4 72 C0
2 B7 FD 93 26 36 3F F7 CC 34 A5 E5 F1 71 D8 31 15
3 04 C7 23 C3 18 96 05 9A 07 12 80 E2 EB 27 B2 75
4 09 83 2C 1A 1B 6E 5A A0 52 3B D6 B3 29 E3 2F 84
5 53 D1 00 ED 20 FC B1 5B 6A CB BE 39 4A 4C 58 CF
6 D0 EF AA FB 43 4D 33 85 45 F9 02 7F 50 3C 9F A8
7 51 A3 40 8F 92 9D 38 F5 BC B6 DA 21 10 FF F3 D2
8 CD 0C 13 EC 5F 97 44 17 C4 A7 7E 3D 64 5D 19 73
9 60 81 4F DC 22 2A 90 88 46 EE B8 14 DE 5E 0B DB
A E0 32 3A 0A 49 06 24 5C C2 D3 AC 62 91 95 E4 79
B E7 C8 37 6D 8D D5 4E A9 6C 56 F4 EA 65 7A AE 08
C BA 78 25 2E 1C A6 B4 C6 E8 DD 74 1F 4B BD 8B 8A
D 70 3E B5 66 48 03 F6 0E 61 35 57 B9 86 C1 1D 9E
E E1 F8 98 11 69 D9 8E 94 9B 1E 87 E9 CE 55 28 DF
F 8C A1 89 0D BF E6 42 68 41 99 2D 0F B0 54 BB 16

[Image Description: Two green arrows pointing right, forming a cycle.]

| 00 | 12 | 0C | 08 |
|---|---|---|---|
| 04 | 04 | 00 | 23 |
| 12 | 12 | 13 | 19 |
| 14 | 00 | 11 | 19 |

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | F2 | 63 | 26 |
| C9 | C9 | 7D | D4 |
| FA | 63 | 82 | D4 |

## Page 25
Structure of one round

[Image Description: Block diagram of AES structure highlighting the "ShiftRows" step inside the round. The structure is: State -> SubBytes -> State -> ShiftRows -> State -> MixColumns -> State -> AddRoundKey -> State. Note: "1. One AddRoundKey is applied before the first round. 2. The third transformation is missing in the last round."]

## Page 26
ShiftRows

## Page 27
63 C9 FE 30

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | F2 | 63 | 26 |
| C9 | C9 | 7D | D4 |
| FA | 63 | 82 | D4 |

| 63 | C9 | FE | 30 |
|---|---|---|---|

[Image Description: Diagram explaining ShiftRows. A State matrix is shown. A yellow box labeled "ShiftRow" with arrows pointing left indicates a "Shift left". Text: "Row 0: no shift", "Row 1: 1-byte shift", "Row 2: 2-byte shift", "Row 3: 3-byte shift". The output is a new State matrix.]

## Page 28
[Image Description: A diagram showing the ShiftRows operation. The input State matrix is on the left. Arrows show the cyclic left shift of each row: row 0 shifts by 0, row 1 by 1, row 2 by 2, row 3 by 3. The middle shows the rows being shifted. The resulting State matrix is on the right.]

## Page 29
Structure of one round

[Image Description: Block diagram of AES structure highlighting the "MixColumns" step inside the round. The structure is: State -> SubBytes -> State -> ShiftRows -> State -> MixColumns -> State -> AddRoundKey -> State. Note: "1. One AddRoundKey is applied before the first round. 2. The third transformation is missing in the last round."]

## Page 30
[Image Description: MixColumns matrix multiplication. A 4x4 matrix [02 03 01 01; 01 02 03 01; 01 01 02 03; 03 01 01 02] is multiplied by the State Matrix [s0,0 s0,1 s0,2 s0,3; s1,0 ...]. The result is a new State Matrix [s'0,0 s'0,1 s'0,2 s'0,3; ...].]

## Page 31
AES Mix Column

| 02 | 03 | 01 | 01 |
|---|---|---|---|
| 01 | 02 | 03 | 01 |
| 01 | 01 | 02 | 03 |
| 03 | 01 | 01 | 02 |
* 

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | 63 | 26 | F2 |
| 7D | D4 | C9 | C9 |
| D4 | FA | 63 | 82 |
= 
• Predefined matrix
• State Array
• New State Array

## Page 32
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | 63 | 26 | F2 |
| 7D | D4 | C9 | C9 |
| D4 | FA | 63 | 82 |

| ? |
|---|
• Predefined matrix
• State Array
• New State Array
\[ \{02\} * \{63\} \oplus \{03\} * \{F2\} \oplus \{01\} * \{7D\} \oplus \{01\} * \{D4\} \]
\[ \begin{array}{c} X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1 \\ 0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 0 \end{array} \]
\[ \{02\} = 0000\ 0010 = X \]

## Page 33
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the first column.]

| ? |
|---|
- Predefined matrix
- State Array
- New State Array
{02} \*{63} @ {03} \*{F2} @{01} \*{7D} @{01} \*{D4}
[Image Description: Diagram showing polynomial representation in GF(2^8). \(X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\) mapped to bits 0 1 1 0 0 0 1 1.]
{02}= 0000 0010 = X {63}= 01100011 = X6 + X5 + X+ 1

## Page 34
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A black asterisk symbol.]

[Image Description: A black horizontal bar symbol.]

[Image Description: A black vertical bar symbol.]

[Image Description: The GF(2^8) symbol in red.]

[Image Description: The equation {02}= 0000 0010 = X in blue and red text.]
[Image Description: The equation {63}= 00111111 = X6 + X5 + X+ 1 in blue and red text.]
[Image Description: A state matrix with a red arrow pointing down the first column.]

| ? |
|---|
- Predefined matrix
- State Array
- New State Array
{02} \*{63} @ {03} \*{F2} @{01} \*{7D} @{01} \*{D4}
[Image Description: The equation {02} * {63} = X * (X6 + X5 + X + 1) = X7 + X6 + X2 + X in blue and red text.]

## Page 35
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the first column.]

| ? |
|---|
- Predefined matrix
- State Array
- New State Array
\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]
\[\mathrm{GF}(2^8)\]
\[\frac{X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1}{1 \quad 1 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1 \quad 0}\]
\[\{02\} *\{63\} = 1 \qquad 1 \qquad 0 \qquad 0 \qquad 0 \qquad 1 \qquad 1 \qquad 0\]

## Page 36
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with '?' in the first cell.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1\]

\[\{03\} = 0000\ 0011 = X+1\]
\[\{F2\} = 11101110 = X^7+X^6 + X^5 + X^3 + X^2 + X^1\]

## Page 37
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with '?' in the first cell.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1\]

\[(X+1)(X^6+X^5+X^3+X^2+X^1)\]
\[X(X^7+X^6+X^5+X^3+X^2+X)+1(X^7+X^6+X^5+X^3+X^2+X)\]
\[(X^8+X^7+X^6+X^4+X^3+X^2)+(X^7+X^6+X^5+X^3+X^2+X)\]
\[X^8 +X^5+X^4+X\]
\[X^8 = X^4 + X^3 + X+1\]
\[X^4 + X^3 + X+1 +X^5+X^4+X\]
\[X^5 + X^3 +1\]

\[\{02\} = 0000\ 0011 = X+1\]
\[\{F2\} = 01101110 = X^6 + X^5 + X^3 + X^2 + X^1\]

## Page 38
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with '?' in the first cell.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[0 \quad 0 \quad 1 \quad 0 \quad 1 \quad 0 \quad 0 \quad 1\]
\[X^5 + X^3 +1\]

\[\{02\} * \{63\} = 0 \quad 1 \quad 1 \quad 1 \quad 1 \quad 1 \quad 1 \quad 0\]
\[\{03\} * \{F2\} = 0 \quad 0 \quad 1 \quad 0 \quad 1 \quad 0 \quad 0 \quad 1\]

## Page 39
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the first column.]

| ? |
|---|
- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[(1)(X^6 + X^5 + X^4 + X^3 + X^2 + 1)\]
\[X^6 + X^5 + X^4 + X^3 + X^2 + 1\]

\[\{01\} = 0000\ 0001 = 1\]
\[\{7D\} = 0111\ 1101 = X^6 + X^5 + X^4 + X^3 + X^2 + 1\]

## Page 40
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | 63 | 26 | F2 |
| 7D | D4 | C9 | C9 |
| D4 | FA | 63 | 82 |

| ? |
|---|
• Predefined matrix
• State Array
• New State Array
\[ \{02\} * \{63\} \oplus \{03\} * \{F2\} \oplus \{01\} * \{7D\} \oplus \{01\} * \{D4\} \]
\[ \frac{X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1}{0 \quad 0 \quad 1 \quad 0 \quad 1 \quad 0 \quad 0 \quad 1} \]
\[ X^6 + X^5 + X^4 + X^3 + X^2 + 1 \]
\[ \{02\} * \{63\} = 0 \quad 1 \quad 1 \quad 1 \quad 1 \quad 1 \quad 0 \]
\[ \{03\} * \{F2\} = 0 \quad 0 \quad 1 \quad 0 \quad 1 \quad 0 \quad 0 \]
\[ \{01\} * \{7D\} = 0 \quad 1 \quad 1 \quad 1 \quad 1 \quad 1 \quad 0 \quad 1 \]

## Page 41
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the first column.]

| ? |
|---|
- Predefined matrix
- State Array
- New State Array

{02} \*{63} @ {03} \*{F2} @{01} \*{7D} @{01} \*{D4}

\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1\]

{01}= 0000 0001 = 1
\[\{D4\} = 1101\ 0100 = X^7 + X^6 + X^4 + X^2\]

## Page 42
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the first column.]

| ? |
|---|
- Predefined matrix
- State Array
- New State Array

{02} \*{63} @ {03} \*{F2} @{01} \*{7D} @{01} \*{D4}

\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[0 \quad 0 \quad 1 \quad 0 \quad 1 \quad 0 \quad 0 \quad 1\]

\[X^7 + X^6 + X^4 + X^2\]

{02} \*{63} = 0 1 1 1 1 1 1 0 {03} \*{F2} = 0 0 1 0 1 0 0 1 {01} \*{7D} = 0 1 1 1 1 1 0 1 {01} \*{D4} = 1 1 0 1 M. Ahan and M.A. Refan 0

## Page 43
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the first column.]

| ? |
|---|
- Predefined matrix
- State Array
- New State Array

{02} \*{63} @ {03} \*{F2} @{01} \*{7D} @{01} \*{D4}

01111110 01010111 00101010 00101001 01111101 011010100 = 01010111 = 00101010 = 11111110

# 11111110= FE

## Page 44
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the first column.]

| FE | ? | ? | ? |
|---|---|---|---|
| ? | ? | ? | ? |
| ? | ? | ? | ? |
| ? | ? | ? | ? |

- Predefined matrix
- State Array
- New State Array

{02} \*{63} @ {03} \*{F2} @{01} \*{7D} @{01} \*{D4}

01111110 01010111 00101010 00101001 01111101 011010100 = 01010111 = 00101010 = 11111110

# 11111110= FE

## Page 45
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with 'FE' in the top-left cell and '?' in the others.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\} = \text{FE}\]
\[\{02\} *\{C9\} \oplus \{03\} *\{63\} \oplus \{01\} *\{D4\} \oplus \{01\} *\{FA\} = ?\]

## Page 46
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A large black asterisk.]

[Image Description: A black vertical line.]

[Image Description: A black horizontal line.]

[Image Description: A black right angle shape.]

[Image Description: A black dot.]

[Image Description: A purple curve.]

[Image Description: A purple letter 'C'.]

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | 63 | 26 | F2 |
| 7D | D4 | C9 | C9 |
| D4 | FA | 63 | 82 |

| ? |
|---|

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[\mathrm{GF}(2^8)\]
\[\{02\} = 0000 0010 = \mathbf{X}\]
\[\{63\} = 01100011 = \mathbf{X}^6 +\mathbf{X}^6 +\mathbf{X}^6 +\mathbf{X}^6\]

## Page 47
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with 'FE' in the top-left cell and '?' in the others.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[\mathrm{GF}(2^8)\]
\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[1 \quad 1 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1 \quad 0\]
\[\{02\} * \{63\} =\]
\[= X^7 + X^6 + X^2 + X\]

## Page 48
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | 63 | 26 | F2 |
| 7D | D4 | C9 | C9 |
| D4 | FA | 63 | 82 |

| ? |
|---|
• Predefined matrix
• State Array
• New State Array

{02} *{63} ⊕ {03}*{F2} ⊕{01}*{7D} ⊕{01}*{D4}

\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1 \quad 0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1\]

\[{03} = 0000\ 0011 = X+1\]

\[{F2} = 11110010 = X^7+X^6+X^5+X^4+X^1\]

## Page 49
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with 'FE' in the top-left cell and '?' in the others.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[\mathrm{GF}(2^8)\]
\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1\]
\[\{02\} = 0000\ 0011 = X+1\]
\[\{F2\} = 11110010 = X^7 + X^6 + X^5 + X^4 + X^1\]

\[(X+1)(X^7+X^6+X^5+X^4+X^1)\]
\[X(X^7+X^6+X^5+X^4+X)+1(X^7+X^6+X^5+X^4+X)\]
\[(X^8+X^7+X^6+X^5+X^2)+(X^7+X^6+X^5+X^4+X)\]
\[X^8+X^4+X^2+X\]
\[X^8 = X^4 + X^3 + X+1\]
\[X^4 + X^3 + X+1 +X^4+X^2+X\]
\[X^3 + X^2+1\]

## Page 50
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with 'FE' in the top-left cell and '?' in the others.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1 \quad 0 \quad 1\]
\[X^3 + X^2+1\]

\[\{02\} * \{63\} = 1 \quad 1 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1 \quad 0\]
\[\{03\} * \{F2\} = 0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1 \quad 0 \quad 1\]

## Page 51
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | 63 | 26 | F2 |
| 7D | D4 | C9 | C9 |
| D4 | FA | 63 | 82 |

| ? |
|---|
• Predefined matrix
• State Array
• New State Array

\[ \{02\} * \{63\} \oplus \{03\} * \{F2\} \oplus \{01\} * \{7D\} \oplus \{01\} * \{D4\} \]

\[ (1) (X^6 + X^5 + X^4 + X^3 + X^2 + 1) \]

\[ \begin{array}{c} X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1 \\ \hline 0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 0 \end{array} \]

\[ X^6 + X^5 + X^4 + X^3 + X^2 + 1 \]

\[ \{01\} = 0000 0001 = 1 \]

\[ \{7D\} = 0111 1101 = X^6 + X^5 + X^4 + X^3 + X^2 + 1 \]

## Page 52
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with 'FE' in the top-left cell and '?' in the others.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[0 \quad 1 \quad 1 \quad 1 \quad 1 \quad 1 \quad 0 \quad 1\]
\[X^6 + X^5 + X^4 + X^3 + X^2 + 1\]

\[\{02\} * \{63\} = 1 \quad 1 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1 \quad 0\]
\[\{03\} * \{F2\} = 0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1 \quad 0 \quad 1\]
\[\{01\} * \{7D\} = 0 \quad 1 \quad 1 \quad 1 \quad 1 \quad 1 \quad 0 \quad 1\]

## Page 53
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | 63 | 26 | F2 |
| 7D | D4 | C9 | C9 |
| D4 | FA | 63 | 82 |

| ? |
|---|
• Predefined matrix
• State Array
• New State Array

\[ \{02\} * \{63\} \oplus \{03\} * \{F2\} \oplus \{01\} * \{7D\} \oplus \{01\} * \{D4\} \]

\[ (1) \quad (X^7 + X^6 + X^4 + X^2) \]

\[ \begin{array}{c} X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + \\ 0 \quad 0 \quad 0 \quad 0 \quad 0 \quad 0 \end{array} \]

\[ X^7 + X^6 + X^4 + X^2 \]

\[ \{01\} = 0000 \ 0001 = 1 \]

\[ \{D4\} = 1101 \ 0100 = X^7 + X^6 + X^4 + X^2 \]

## Page 54
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with 'FE' in the top-left cell and '?' in the others.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\}\]

\[X^7 + X^6 + X^5 + X^4 + X^3 + X^2 + X^1 + 1\]
\[1 \quad 1 \quad 0 \quad 1 \quad 0 \quad 1 \quad 0 \quad 0\]
\[X^7 + X^6 + X^4 + X^2\]

\[\{02\} * \{63\} = 1 \quad 1 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1 \quad 0\]
\[\{03\} * \{F2\} = 0 \quad 0 \quad 0 \quad 0 \quad 1 \quad 1 \quad 0 \quad 1\]
\[\{01\} * \{7D\} = 0 \quad 1 \quad 1 \quad 1 \quad 1 \quad 1 \quad 0 \quad 1\]
\[\{01\} * \{D4\} = 1 \quad 1 \quad 0 \quad 1 \quad 0 \quad 1 \quad 0 \quad 0\]

## Page 55
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the first column.]

| ? |
|---|
- Predefined matrix
- State Array
- New State Array

{02} \*{63} @ {03} \*{F2} @{01} \*{7D} @{01} \*{D4}

11000110 11001011 10110110 00001101 01111101 11010100 = 11001011 = 10110110 = 01100010

01100010= 62

## Page 56
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the first column.]

| 62 | ? | ? | ? |
|---|---|---|---|
| ? | ? | ? | ? |
| ? | ? | ? | ? |
| ? | ? | ? | ? |

- Predefined matrix
- State Array
- New State Array

{02} \*{63} @ {03} \*{F2} @{01} \*{7D} @{01} \*{D4}

11000110 11001011 10110110 00001101 01111101 11010100 = 11001011 = 10110110 = 01100010

# 01100010= 62

## Page 57
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

[Image Description: A state matrix with a red arrow pointing down the second column.]

| 62 | ? | ? | ? |
|---|---|---|---|
| ? | ? | ? | ? |
| ? | ? | ? | ? |
| ? | ? | ? | ? |

- Predefined matrix
- State Array
- New State Array

{02} \*{63} @ {03} \*{F2} @{01} \*{7D} @{01} \*{D4} = 62 {02} \*{C9} @ {03} \*{63} @{01} \*{D4} @{01} \*{FA} = ?

## Page 58
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with '62' in the top-left cell and '?' in the others.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\} = 62\]
\[\{02\} *\{C9\} \oplus \{03\} *\{63\} \oplus \{01\} *\{D4\} \oplus \{01\} *\{FA\} = ?\]
\[\{02\} *\{FE\} \oplus \{03\} *\{26\} \oplus \{01\} *\{C9\} \oplus \{01\} *\{63\} = ?\]

## Page 59
[Image Description: A diagram showing MixColumns. A predefined matrix [02 03 01 01; ...] is multiplied by a State Array [63 C9 FE 30; ...] to produce a New State Array with '62' in the top-left cell and '?' in the others.]

- Predefined matrix
- State Array
- New State Array

\[\{02\} *\{63\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{7D\} \oplus \{01\} *\{D4\} = 62\]
\[\{02\} *\{C9\} \oplus \{03\} *\{63\} \oplus \{01\} *\{D4\} \oplus \{01\} *\{FA\} = ?\]
\[\{02\} *\{FE\} \oplus \{03\} *\{26\} \oplus \{01\} *\{C9\} \oplus \{01\} *\{63\} = ?\]
\[\{02\} *\{30\} \oplus \{03\} *\{F2\} \oplus \{01\} *\{C9\} \oplus \{01\} *\{82\} = ?\]

## Page 60
02 03 01 01 01 02 03 01 01 02 03 03 01 01 02

| 63 | C9 | FE | 30 |
|---|---|---|---|
| F2 | 63 | 26 | F2 |
| 7D | D4 | C9 | C9 |
| D4 | FA | 63 | 82 |

| 62 | 02 | 27 | 26 |
|---|---|---|---|
| CF | 92 | 91 | 0D |
| 0C | 0C | F4 | D6 |
| 99 | 18 | 30 | 74 |

- Predefined matrix
- State Array
- New State Array
Note: All values shown are calculated using AES GF(2^8) arithmetic.

## Page 61
Structure of one round

[Image Description: Block diagram of AES structure highlighting the "AddRoundKey" step inside the round. The structure is: State -> SubBytes -> State -> ShiftRows -> State -> MixColumns -> State -> AddRoundKey -> State. Note: "1. One AddRoundKey is applied before the first round. 2. The third transformation is missing in the last round."]

## Page 62
Add Round Key

| 62 | 02 | 27 | 26 |
|---|---|---|---|
| CF | 92 | 91 | 0D |
| 0C | 0C | F4 | D6 |
| 99 | 18 | 30 | 74 |

[Image Description: A plus symbol in a circle (XOR).]

| F2 | 19 | 28 | 57 |
|---|---|---|---|
| 77 | FA | D1 | 5C |
| 66 | DC | 29 | 00 |
| F3 | 21 | 41 | 6A |

| ? | ? | ? | ? |
|---|---|---|---|
| ? | ? | ? | ? |
| ? | ? | ? | ? |
| ? | ? | ? | ? |

State
Round Key
New State

[Image Description: Diagram illustrating AddRoundKey. A State matrix and a Key matrix go into an "AddRoundKey" operation to produce a New State matrix.]

## Page 63
Add Round Key

| 62 | 02 | 27 | 26 |
|---|---|---|---|
| CF | 92 | 91 | 0D |
| 0C | 0C | F4 | D6 |
| 99 | 18 | 30 | 74 |
• State

62 ⊕ F2 CF ⊕ 77
62 = 01100010 CF = 11001111 F2 = 11110010 77 = 01110111
90 10010000 10111000
B8

| F2 | 19 | 28 | 57 |
|---|---|---|---|
| 77 | FA | D1 | 5C |
| 66 | DC | 29 | 00 |
| F3 | 21 | 41 | 6A |
• Round Key

0C ⊕ 66
0C = 00001100 66 = 01100110
6A
=
• New State

99 ⊕ F3
99 = 10011001 F3 = 11110011
01101010 6A
6A

## Page 64
Structure of one round

[Image Description: Block diagram of AES structure highlighting the "AddRoundKey" step inside the round. The structure is: State -> SubBytes -> State -> ShiftRows -> State -> MixColumns -> State -> AddRoundKey -> State.]

## Page 65
5
## Quick Recap
- Pre-round Transformation (Add Round Key \(K_{0}\))
- Transformations in one round
- SubByte- ShiftRows- One bit, two bit and three-bit rotations
- Mix Column- Galois field (GF) arithmetic
- AddRoundKey
- Corresponding Cell XOR
- How Key Expansion process works?

## Page 66
For creating round keys, AES uses a key Expansion process

## Page 67
Key expansion process

| Round | Words |
|---|---|
| Pre-round | W0 W1 W2 W3 |
| 1 | W4 W5 W6 W7 |
| 2 | W8 W9 W10 W11 |
| ... | ... |
| Nr | W4Nr W4Nr+1 W4Nr+2 W4Nr+3 |

[Image Description: Block diagram of AES structure, similar to previous pages, showing Key Expansion generating round keys from the cipher key.]

## Page 68
(Note: This page contains a long string of numbers "1 1 1 1 1 1 1 1 1 1 2 1 1 1..." likely representing a bitstream artifact.)

## Page 69
Key Expansion

[Image Description: Diagram of Key Expansion. Left: Table of Rcon (Round constants) in Hex (Round 1: 01 00 00 00, Round 2: 02 00 00 00, etc.). Right: A flowchart showing the generation of words. A box "Making of ti (temporary) words i = 4 Nr" shows w[i-1] -> RotWord -> SubWord -> XOR with Rcon[i/4] -> ti. Below the chart, the formula for w[i] is shown.]

## Page 70
Initial Cipher Key = 2B 7E 15 16 28 AE D2 A6 AB F7 97 75 46 20 63 ED
Split into 4 words

\[
\begin{align*}
w[0] &= 2b \ 7e \ 15 \ 16 \\
w[1] &= 28 \ ae \ d2 \ a6 \\
w[2] &= ab \ f7 \ 15 \ 88 \\
w[3] &= 09 \ cf \ 4f \ 3c
\end{align*}
\]

## Page 71
Key Expansion Process

Initial Cipher Key = 2B 7E 15 16 28 AE D2 A6 AB F7 97 75 46 20 63 ED

[Image Description: State matrix for W0-W3. W0: 2B, 7E, 15, 16. W1: 28, AE, D2, A6. W2: AB, F7, 97, 75. W3: 46, 20, 63, ED. An arrow points right to a new matrix W4-W6 (partially shown) with '?' marks.]

\[\mathbf{i} = \mathbf{4}\]
\[w[i] = \left\{ \begin{array}{ll}w[i - 4]\oplus \mathbf{SubWord}(\mathbf{RotWord}(w[i - 1]))\oplus \mathbf{Rcon}i / 4),\] \[\mathbf{w}[i - 4]\oplus w[i - 1], \end{array} \right.\]

## Page 72
0 1 2 3 4 5 6 7 8 9 A B C D E F 0 63 7C 77 7B F2 6B 6F C5 30 01 67 2B FE D7 AB 76 1 CA 82 C9 7D FA 59 47 F0 AD D4 A2 AF 9C A4 72 C0 2 B7 FD 93 26 36 3F F7 CC 34 A5 E5 F1 71 D8 31 15 3 04 C7 23 C3 18 96 05 9A 07 12 80 E2 EB 27 B2 75 4 09 83 2C 1A 1B 6E 5A A0 52 3B D6 B3 29 E3 2F 84 5 53 D1 00 ED 20 FC B1 5B 6A CB BE 39 4A 4C 58 CF 6 D0 EF AA 4F B3 43 4D 33 85 45 F9 02 7F 50 3C 9F A8 7 51 A3 40 8F 92 9D 38 F5 BC B6 DA 21 10 FF F3 D2 8 CD 0C 13 EC 5F 97 44 17 C4 A7 7E 3D 64 5D 19 73 9 60 81 4F DC 22 2A 90 88 46 EE B8 14 DE 5E 0B DB A E0 32 3A 0A 49 06 24 5C C2 D3 AC 62 91 95 E4 79 B E7 C8 37 6D 8D D5 4E A9 6C 6E 8D D4 7A 1F 4B BD 8B 8A C BA 78 25 2E 1C A6 B4 C6 E8 DD 74 1F 4B BD 8B 8A D 70 3E B5 66 48 03 F6 0E 61 35 57 B9 86 C1 1D 9E E E1 F8 98 11 69 D9 8E 94 9B 1E 87 E9 CE 55 28 DF F 8C A1 89 0D BF E6 42 68 41 99 2D 0F B0 54 BB 16

t => w3 = 09 CF 4F 3C RotWord(t) = CF 4F 3C 09 SubWord(t) = 8A 84 EB 01
t ® Rcon[1] = 8B 84 EB 01 = 10001011 10000100 11101011 00000001
w0 = 2B 7E 15 16 = 00101011 01111110 00010101 00010110
w0 ® temp = A0 FA FE 17 = 10100000 11111010 11111110 00010111
w[i] = { w[i - 4] ⊕ SubWord(RotWord(w[i - 1])) ⊕ Rcon[i/4], if i mod 4 = 0 w[i - 4] ⊕ w[i - 1], otherwise

[Image Description: A red plus sign symbol.]

## Page 73
Key Expansion Process

Initial Cipher Key = 2B 7E 15 16 28 AE D2 A6 AB F7 97 75 46 20 63 ED

[Image Description: State matrix for W0-W3. W0: 2B, 7E, 15, 16. W1: 28, AE, D2, A6. W2: AB, F7, 97, 75. W3: 46, 20, 63, ED. An arrow points right to a new matrix W4-W7. W4: A0, FA, FE, 17. W5, W6, W7 are blank.]

\[\mathbf{i} = 5\]
\[\mathbf{w}[i] = \left\{ \begin{array}{ll}w[i - 4]\oplus \mathbf{SubWord}(\mathbf{RotWord}(w[i - 1]))\oplus \mathbf{Rcon}(i / 4),\] \[\mathbf{w}[i - 4]\oplus w[i - 1], \end{array} \right.\]

## Page 74
6] w[6] = w[2] ⊕ w[5] = 23 A3 39 39 [i= 7] w[7] = w[3] ⊕ w[6] = 2A 6C 76 05

\[w[i] = \begin{cases} w[i-4] \oplus \text{SubWord}(\text{RotWord}(w[i-1])) \oplus \text{Rcon}[i/4], & \text{if } i \mod 4 = 0 \\ w[i-4] \oplus w[i-1], & \text{otherwise} \end{cases}\]

## Page 75
Key Expansion Process (What we can do next?)

Initial Cipher Key = 2B 7E 15 16 28 AE D2 A6 AB F7 97 75 46 20 63 ED

[Image Description: State matrix for W0-W3. W0: 2B, 7E, 15, 16. W1: 28, AE, D2, A6. W2: AB, F7, 97, 75. W3: 46, 20, 63, ED. An arrow points right to a new matrix W4-W7 with W4: A0, FA, FE, 17. Another arrow points right to a matrix with '?' marks.]

\[w[i] = \begin{cases} w[i-4] \oplus \text{SubWord}(\text{RotWord}(w[i-1])) \oplus \text{Rcon}[i/4], & \text{if } i \mod 4 = 0 \\ w[i-4] \oplus w[i-1], & \text{otherwise} \end{cases}\]
i=8

## Page 76
Decryption

## Page 77
Ciphers and inverse ciphers of the original design

Encryption (left side)
Each round transforms the plaintext forward using 4 main steps:
SubBytes: Non- linear byte substitution using S- box.
ShiftRows: Cyclic shift of rows for diffusion.
MixColumns: Mixes bytes within columns (linear transformation).
AddRoundKey: XOR with round key \(W_{i}\)

[Image Description: Block diagram showing encryption and decryption processes. Left side (Encryption): Cipher key generates keys W0-W43. Plaintext goes through AddRoundKey, then 9 rounds of SubBytes, ShiftRows, MixColumns, AddRoundKey, and a final round (without MixColumns). Output is Ciphertext. Right side (Decryption): Cipher key generates inverse keys. Ciphertext goes through AddRoundKey, InvShiftRows, InvSubBytes, AddRoundKey, InvMixColumns (in a loop), and final AddRoundKey to produce Plaintext.]

## Page 78
1. Ciphers and inverse ciphers of the original design

- Decryption (right side)- Each round transforms the plaintext forward using 4 main steps:
- InvShiftRows: Reverses row shifts.- InvSubBytes: Uses inverse S-box to undo substitution.- AddRoundKey: Same XOR operation (self-inverse)- InvMixColumns: Reverses column mixing

[Image Description: Same block diagram as Page 77, focusing on the right side (Decryption).]

## Page 79
Invertibility of SubBytes and ShiftRows
In encryption, data passes through SubBytes \(\longrightarrow\) ShiftRows To decrypt, each step must be undone in reverse order: InvShiftRows \(\longrightarrow\) InvSubBytes This reversal ensures that the decryption perfectly restores the original state

[Image Description: Diagram showing the inverse relationship between encryption and decryption steps. SubBytes -> ShiftRows is inverted by InvShiftRows -> InvSubBytes.]

\[C = \mathrm{AddRoundKey}(\mathrm{MixColumns}(\mathrm{ShiftRows}(\mathrm{SubBytes}(P))))\]
\[P = \mathrm{InvSubBytes}(\mathrm{InvShiftRows}(\mathrm{InvMixColumns}(\mathrm{AddRoundKey}(C))))\]

## Page 80
SubByte & InvSubByte

At Encryption Stage

[Image Description: S-box table for AES encryption.]

At Decryption Stage

[Image Description: Inverse S-box table for AES decryption.]

## Page 81
ShiftRows

[Image Description: Diagram showing ShiftRows operation on a State matrix. Rows are shifted left by 0, 1, 2, and 3 bytes respectively.]

## Page 82
InvShiftRows

[Image Description: Diagram showing InvShiftRows operation on a State matrix. Rows are shifted right by 0, 1, 2, and 3 bytes respectively.]

## Page 83
(Note: This page contains a long sequence of numbers 2 to 1358, likely an artifact.)

## Page 84
Questions !