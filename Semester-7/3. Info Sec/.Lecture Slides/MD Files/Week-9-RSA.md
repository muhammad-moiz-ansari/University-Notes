# Week-9-RSA.pdf

## Page 1
Risvest-Shamir-Adleman (RSA)
# Asymmetric-Key Cryptography

[Image Description: Three small images. Left: Two locks, one open and one closed. Middle: A blue box labeled "Secret key" representing "Symmetric-key cryptography". Right: A green box with a pink key and a black key labeled "Public key" and "Private key" representing "Asymmetric-key cryptography".]

RSA principles, calculations and practical use
M.A Khan

## Page 2
# Recap: classical ciphers

[Image Description: A tree diagram of Traditional Ciphers. Splits into Substitution ciphers and Transposition ciphers. Substitution splits into Monoalphabetic (Rot-13, Caesar, Affine cipher) and Polyalphabetic (Vigenère). Transposition splits into Railfence, Columnar.]

## Page 3
Two key models
• Symmetric • Asymmetric

[Image Description: Top: Sender -> Plaintext -> Encryption -> Ciphertext -> Decryption -> Plaintext -> Receiver. 
Bottom: Cryptography tree splitting into Symmetric-key (Secret-key) and Asymmetric-key (Public-key).]

## Page 4
DES: one shared key

[Image Description: Left: Block diagram of DES encryption. 64-bit plaintext -> Initial permutation -> Round 1 to Round 16 -> Final permutation -> 64-bit ciphertext. Round key generator creates keys K1..K16 from a 64-bit key. A zoomed-in view shows the Feistel round equations: Li = Ri-1, Ri = Li-1 XOR F(Ri-1, Ki).
Right: Symmetric vs Asymmetric key boxes. Below: Diagram showing Alice and Bob using a "Shared secret key" to Encrypt/Decrypt a message.]

## Page 5
AES: one shared key

[Image Description: Left: Block diagram of AES encryption. 128-bit plaintext -> Round 1 to Round 10 -> 128-bit ciphertext. Round key generator creates keys K0..K10. A zoomed-in round shows SubByte, ShiftRow, MixColumn, AddRoundKey steps. 
Right: Symmetric vs Asymmetric key boxes. Below: Diagram showing Alice and Bob using a "Shared secret key" to Encrypt/Decrypt a message.]

## Page 6
How can Alice send Bob a secret message without first sharing a secret key?

## Page 7
Why public- key cryptography?
Anyone can encrypt using the receiver's public key. Only the receiver keeps the matching private key. Authenticating the public key is still essential. Digital signatures are a separate use of key pairs.

[Image Description: Diagram showing Alice encrypting a message with Bob's public key. The ciphertext is sent to Bob. Bob decrypts it with his private key. A dotted line shows Bob's public key is distributed "To the public".]

## Page 8
A public and a private key

[Image Description: Top: Symmetric (Secret key) vs Asymmetric (Public key / Private key) boxes. Below: Cryptography tree. Bottom: A diagram showing Alice encrypting with Bob's public key, sending to Bob, who decrypts with his private key. Bob's public key is distributed to the public.]

## Page 9
Sending a message to Bob
Alice uses Bob's public key. She sends the ciphertext to Bob. Bob uses his private key to decrypt.

[Image Description: A diagram showing a message being locked with "B public key" (a key icon) and unlocked with "B private key" (a key icon). Text: "The public key locks; the private key unlocks."]

The public key must genuinely belong to Bob.

## Page 10
Whose key should we use?

| Action | Whose Key | Which Key | Explanation |
|---|---|---|---|
| B wants to send A an encrypted message | A's key | Public key | Whenever an encrypted message is to be sent the recipient's key is always used and never the sender's keys. |
| A wants to read an encrypted message sent by B | A's key | Private key | An encrypted message can only be read by using the recipient's private key. |
| B wants to send a copy to himself of the encrypted message that he sent to A | B's key | Public key to encrypt / Private key to decrypt | An encrypted message can only be read by the recipient's private key. B would need to encrypt it with his own public key and then use his private key to decrypt it. |
| B receives an encrypted reply message from A | B's key | Private key | The recipient's private key is used to decrypt received messages. |
| B wants C to read A's reply message that he received | C's key | Public key | The message should be encrypted with C's public key for her to decrypt and read it with her private key. |

[Image Description: Diagram showing the public key distribution channel. A generates a Public key and Private key. The public key is sent to B. A encrypts a message with the public key. The ciphertext is sent over an insecure channel. B decrypts with the private key. Formula: P = g(K_private, C), C = f(K_public, P).]

To send: use the receiver's public key. To read: use your own private key.

## Page 11
Check your understanding
Which key does Alice use to encrypt a message for Bob? Which key does Bob use to decrypt it?

## Page 12
## One key versus a key pair

[Image Description: Top: Symmetric (Secret key) vs Asymmetric (Public key / Private key) boxes. 
Bottom left: (a) Symmetric-key cryptography diagram showing Alice and Bob sharing the same key for Encryption/Decryption.
Bottom right: (b) Asymmetric-key cryptography diagram showing Alice encrypting with a public key and Bob decrypting with a private key.]

## Page 13
Who keeps which key?
Symmetric encryption  Both parties protect a shared secret key.  Different pairs may need different keys.
Public- key encryption  Each user has a public/private key pair.  Only the private key must remain secret.

[Image Description: Top: Diagram showing A encrypting with B's public key, sending over insecure channel, B decrypting with B's private key. Formula: P = g(K_private, C), C = f(K_public, P). Bottom: A block diagram showing symmetric encryption with an n-bit plaintext, Encryption, k-bit key, Decryption, n-bit ciphertext.]

## Page 14
RSA and symmetric ciphers
AES and DES Use substitution and permutation to transform fixed- size blocks.
RSA
Uses modular arithmetic on integers. It is slower for large messages, so hybrid encryption uses AES for data.

[Image Description: Top: Diagram showing A encrypting with B's public key, sending over insecure channel, B decrypting with B's private key. Formula: P = g(K_private, C), C = f(K_public, P). Bottom: A block diagram showing symmetric encryption with an n-bit plaintext, Encryption, k-bit key, Decryption, n-bit ciphertext.]

## Page 15
RSA: the complete process

[Image Description: A code block for Algorithm 10.2 RSA Key Generation:
RSA_Key_Generation
{
Select two large primes p and q such that p != q.
n <- p x q
phi(n) <- (p-1) x (q-1)
Select e such that 1 < e < phi(n) and e is coprime to phi(n)
d <- e^-1 mod phi(n) // d is inverse of e modulo phi(n)
Public_key <- (e, n) // To be announced publicly
Private_key <- d // To be kept secret
return Public_key and Private_key
}]

In RSA, e and n are announced to the public; d and \(\Phi\) are kept secret.

[Image Description: A diagram showing encryption and decryption. A sends a message P encrypted with C = P^e mod n to B. B calculates keys by selecting p, q, n=p*q, selecting e and d. B decrypts with P = C^d mod n.]

In RSA, the tuple \((e, n)\) is the public key; the integer \(d\) is the private key.

## Page 16
Key generation: choose p, q and e
Choose distinct primes: \(p = 13, q = 11\)
\(n = 13\times 11 = 143\) \(n = \phi (p)12\times \phi (q)10 = 120\)
Choose \(e = 13\) gcd(13, 120) = 1
Next: find d such that 13d = 1 (mod 120).

[Image Description: Algorithm 10.2 RSA Key Generation block, identical to the previous page.]

In RSA, \(e\) and \(n\) are announced to the public; \(d\) and \(\Phi\) are kept secret.

## Page 17
Ttient and the search for d
Definition
\(\phi (n) =\) number of integers \(\leq n\) that are coprime with n.
Example \(n = 5\)
Numbers: 1, 2, 3, 4, 5
gcd(1,5)=1
gcd(2,5)=1
gcd(3,5)=1
gcd(4,5)=1
gcd(5,5)=5
\(\rightarrow \phi (5) = 4\)
Conclusion:
For any prime number p, \(\phi (p) = p - 1\)
We need d such that 13 x d = 1 (mod 120)

| k | (1 + 120k) | d = (1 + 120k)/13 |
|---|---|---|
| 1 | 121 | 9.31 x |
| 2 | 241 | 18.53 x |
| 3 | 361 | 27.77 x |
| 4 | 481 | 37 √ |

## Page 18
Finding d with Euclid's algorithm
Given: \(\mathbf{e} = 13\) , mod = 120 We need d such that \(13 \times \mathbf{d} \equiv 1\) (mod 120)
Step 1: Apply Euclidean Algorithm \(120 = 13 \times 9 + 3\) \(13 = 3 \times 4 + 1\) \(3 = 1 \times 3 + 0\)
Step 2: Back Substitution \(1 = 13 - 3 \times 4\) But \(3 = 120 - 13 \times 9\) \(\rightarrow 1 = 13 - (120 - 13 \times 9) \times 4\) \(\rightarrow 1 = 13(1 + 36) - 120 \times 4\) \(\rightarrow 1 = 13 \times 37 - 120 \times 4\)

## Page 19
Key generation: verify the key pair
d = 37 \(13\times 37 = 481 = 4\times 120 + 1\) So ed = 1 (mod 120).
Public key: (13, 143) Private key: (37, 143)
Keep d, p, q and \(\Phi (n)\) secret. We now have both keys.

[Image Description: Algorithm 10.2 RSA Key Generation block, identical to previous pages.]

In RSA, \(e\) and \(n\) are announced to the public; \(d\) and \(\Phi\) are kept secret.

## Page 20
Encrypt, then recover the message
Textbook RSA \(0\leq M< n\)
Encryption: \(\mathrm{C} = \mathrm{M}^{\mathrm{e}}\) mod n Decryption: \(\mathrm{M} = \mathrm{C}^{\mathrm{d}}\) mod n
Using (e, n) = (13, 143) and \(\mathrm{d} = 37\) , let \(\mathrm{M} = 13\) .
\(\mathrm{C} = 13^{13}\) mod \(143 = 52\) \(\mathrm{M} = 52^{37}\) mod \(143 = 13\)
## Encryption
Algorithm 10.3 RSA encryption

| RSA_Encryption (P, e, n) // P is the plaintext in Zn and P < n { C <- Fast_Exponentiation (P, e, n) // Calculation of (P^e mod n) return C } |
|---|

In RSA, p and q must be at least 512 bits; n must be at least 1024 bits. If the plaintext P is larger than n, then P has to be encrypted letter by letter.
These small examples explain the arithmetic. Real encryption uses RSA- OAEP. Long messages use hybrid encryption.
## Decryption
Algorithm 10.4 RSA decryption

| RSA_Decryption (C, d, n) //C is the ciphertext in Zn { P <- Fast_Exponentiation (C, d, n) // Calculation of (C^d mod n) return P } |
|---|

## Page 21
Worked example: encoding "NO"
Jennifer creates a pair of keys for herself. She chooses \(p = 397\) and \(q = 401\) . She calculates \(n = 159197\) . She then calculates \(\phi (n) = 158400\) . She then chooses \(e = 343\) and \(d = 12007\) . Show how Ted can send a message to Jennifer if he knows \(e\) and \(n\) .
Suppose Ted wants to send the message "NO" to Jennifer. He changes each character to a number (from 00 to 25), with each character coded as two digits. He then concatenates the two coded characters and gets a four- digit number. The plaintext is 1314. Figure shows the process.

[Image Description: A diagram showing Ted encoding "NO" to P=1314. The public key (343, 159197) is used to encrypt C = 1314^343 mod 159197 = 33677. Jennifer uses her private key (12007) to decrypt P = 33677^12007 mod 159197 = 1314, which decodes back to "NO".]

## Page 22
Large- number example: primes
Here is a more realistic example. We choose a 512- bit \(p\) and \(q\) , calculate \(n\) and \(\phi (n)\) , then choose \(e\) and test for relative primeness with \(\phi (n)\) . We then calculate \(d\) . Finally, we show the results of encryption and decryption. The integer \(p\) is a 159- digit number.

| p =961303453135835045741915812806154279093098455949962158225831508796 479404550564706384912571601803475031209866660649242019180878066742 1096063354219926661209 |
|---|
| q =120601919572314469182767942044508960015559250546370339360617983217 314821484837646592153894532091752252732268301071206956046025138871 45524969000359660045617 |

Historical teaching example. The key size shown is not a deployment recommendation.

## Page 23
Step 1: compute n and \(\phi(n)\)
The modulus n = p × q. It has 309 digits.

| n =11593504173967614968892509864615887523771457375451447754855261376 147885408326350817276878815968325168468849300625485764111250162414 55233918292716250765677272460097082714127730434960500556347274566 628060099924037102991424472292215772798531727033839381334692684137 327622000966676671831831088373420823444370953 |
|---|

\(\phi (n) = (p - 1)(q - 1)\) has 309 digits.

| φ(n) =11593504173967614968892509864615887523771457375451447754855261376 147885408326350817276878815968325168468849300625485764111250162414 5523391829271625076567751054233608492916752034482627988117554787657 013923444405716989581728196098226361075467211864612171359107358640 614008885170265377272764467341066243857664128 |
|---|

## Page 24
Step 2: choose e and calculate d
B chooses e = 35535 (the ideal is 65537) and tests it to make sure it is relatively prime with φ(n). He then finds the inverse of e modulo φ(n) and calls it d.

| e =35535 |
|---|
| d =580083028600377639360936612896779175946690620896509621804228661113 805938528223587317062869100300217108590443384021707298690876006115 306202524959884448047568240966247081485817130463240644077704833134 010850947385295645071936774061197326557424237217617674620776371642 0760033708533328853214470885955136670294831 |

## Page 25
Step 3: encode and encrypt
A wants to send the message "THIS IS A TEST", which can be changed to a numeric value using the 00- 26 encoding scheme (26 is the space character).
P = 1907081826081826002619041819
The ciphertext calculated by A is \(\mathbf{C} = \mathbf{P}^{\mathrm{e}}\) , which is
C = 475309123646226827206365550610545180942371796070491716523239243054 452960613199328566617843418359114151197411252005682979794571736036 101278218847892741566090480023507190715277185914975188465888632101 148354103361657898467968386763733765777465625079280521148141844048 14184430812773059004692874248559166462108656
Formula in the excerpt: \(\mathbf{C} = \mathbf{M}^{\mathrm{e}}\) mod n (the reduction modulo n is essential).

## Page 26
Step 4: decrypt and decode
B can recover the plaintext from the ciphertext using \(\mathbf{P} = \mathbf{C}^{d}\) , which is
P = 1907081826081826002619041819
The recovered plaintext is "THIS IS A TEST" after decoding.
Formula in the excerpt: \(\mathbf{M} = \mathbf{C}^{d}\) mod n, followed by decoding.

## Page 27
Why recovering the message is hard
Anyone can compute \(\mathbf{C} = \mathbf{M}^{\mathrm{e}}\) mod n. The private key makes the reverse practical.

[Image Description: A diagram showing Alice encrypting P to C = P^e mod n (Polynomial complexity). Eve in the middle tries to compute P = C^(1/e) mod n (Exponential complexity). Bob decrypts C to P = C^d mod n (Polynomial complexity). The message C travels over an insecure channel.]

The diagram is an intuition. It does not prove exponential attack complexity.

## Page 28
Factoring the public modulus
Public: (e, n)  If an attacker factors \(n = p \times q\), \(\phi (n) = (p - 1)(q - 1)\)  Then \(d = e^{- 1} \mod \phi (n)\).
The private key is compromised.

[Image Description: A tree diagram of "Potential attacks on RSA" with branches for: Factorization, Chosen-ciphertext, Encryption exponent (Coppersmith, broadcast, related messages, and short pad), Decryption exponent (Revealed and low exponent), Plaintext (Short message, cyclic, and unconcealed), Modulus (Common modulus). Factorization is highlighted.]

## Page 29
Chosen- ciphertext attack
Target ciphertext: \(\mathrm{C} = \mathrm{M}^{\mathrm{e}}\) mod n Choose r with gcd(r, n) = 1.
Submit \(\mathrm{C}^{\prime} = \mathrm{C}\times \mathrm{r}^{\mathrm{e}}\) mod n to a decryption oracle. It returns \(\mathrm{M}^{\prime} = \mathrm{M}\times \mathrm{r}\) mod n.
Recover \(\mathrm{M} = \mathrm{M}^{\prime}\times \mathrm{r}^{- 1}\) mod n.

[Image Description: Same RSA attack tree. Chosen-ciphertext is highlighted.]

This attack needs access to a decryption oracle and textbook RSA.

## Page 30
Small e and an unpadded message
For textbook RSA, if \(\mathrm{M}^{\mathrm{e}}< \mathrm{n}\) , then \(\mathrm{C} = \mathrm{M}^{\mathrm{e}}\) as an integer.
Example: \(\mathrm{e} = 3\) , \(\mathrm{n} = 187\) , \(\mathrm{M} = 5\) \(\mathrm{C} = 5^{3}\) mod \(187 = 125\) Cube root of \(125 = 5\) .
Small e alone does not imply this attack will work.

[Image Description: Same RSA attack tree. Encryption exponent is highlighted.]

## Page 31
A private exponent that is too small
An unusually small d can enable mathematical attacks under specific conditions, such as Wiener's attack.
If the attacker recovers d, they can compute M = Cd mod n.
A private exponent must be generated securely.

[Image Description: Same RSA attack tree. Decryption exponent is highlighted.]

## Page 32
Guessing a predictable message
Example: \(\mathrm{e} = 3\) \(\mathrm{n} = 187\) The secret message is one digit. If \(\mathrm{M} = 7\) , then \(\mathrm{C} = 7^{3}\) mod \(187 = 156\)
The attacker encrypts each guess using the public key. The guess 7 produces 156.

[Image Description: Same RSA attack tree. Plaintext is highlighted.]

Textbook RSA is deterministic: the same message gives the same ciphertext. Randomized encoding prevents this simple guess- and- compare attack.

## Page 33
RSA moduli with a shared prime
Two different RSA moduli can share a prime because of poor key generation.
\(n_{1} = 35 = 5\times 7\) \(n_{2} = 55 = 5\times 11\)
gcd(35, 55) = 5
The attacker factors both moduli and derives both private keys.
This is a shared- prime example.

[Image Description: Same RSA attack tree. Modulus is highlighted.]

## Page 34
RSA is slower than AES for large messages.  How can we use the strengths of both?

## Page 35
Hybrid encryption: AES with RSA
AES encrypts the data. RSA- OAEP encrypts the AES key. The receiver recovers the key, then decrypts the data.

[Image Description: A flowchart of hybrid encryption. Top: Plaintext + AES key -> Encryption -> Encrypted data. AES key + RSA public key -> Encryption -> Encrypted AES key. Both Encrypted data and Encrypted AES key are sent to receiver. At receiver, Encrypted AES key + RSA private key -> Decryption -> AES key. AES key + Encrypted data -> Decryption -> Plaintext.]

## Page 36
RSA: the full picture
Key generation: choose p and q, then calculate n, e and d. Encryption: the sender uses the receiver's public key. Decryption: the receiver uses their private key. Security: protect key generation and use proper encoding. Practice: RSA can protect an AES key in a hybrid system.
Final check: why must Bob's public key be authenticated?