# Week-8-Galios_Field-Hina Ayaz.pdf

## Page 1
1. AES MixColumns formulaFor one column  

AES multiplies it by:  

All multiplication and addition are done in GF(2<sup>8</sup>).  

So:  

\[b_0 = (02\cdot a_0)\oplus (03\cdot a_1)\oplus a_2\oplus a_3\]
\[b_1 = a_0\oplus (02\cdot a_1)\oplus (03\cdot a_2)\oplus a_3\]

and so on.

## Page 2
4x4 example Let's use this AES state:  

We will demonstrate MixColumns on the first column:  

We need:  

The important part is learning how to calculate terms such as \(02 \times d4\) and \(03 \times bf\) .

## Page 3
2. Multiplication by 02 in GF(2^8)In AES:  

\[02\times x\]  

is called xtime.  

Take:  

\[d4 = 11010100\]  

Step 1: Left shift  

\[11010100\rightarrow 10101000\]  

The leftmost bit was 1, so we must perform the AES reduction.  

AES uses the irreducible polynomial:  

\[x^{8} + x^{4} + x^{3} + x + 1\]  

which corresponds to:  

\[1B\]  

Therefore:  

\[02\times d4 = A8\oplus 1B\] \[\qquad = A8\oplus 1B\]  

Binary:  

\[A8 = 10101000\] \[1B = 00011011\] \[\qquad \dots \dots \dots \dots \dots \dots \dots \dots \dots \dots \qquad \dots \dots \dots \dots \dots \dots \dots \dots \dots\] \[10110011\]  

Therefore:

## Page 4
3. Multiplication by 03There is a very useful shortcut:  

\[03\times x = (02\times x)\oplus x\]  

Therefore:  

\[03\times bf = (02\times bf)\oplus bf\]  

First calculate:  

\[02\times bf\]  

Binary:  

\[bf = 10111111\]  

Left shift:  

\[01111110\]

## Page 5
7E - 01111110 1B - 00011011 01100101  

Therefore:  

\[02\times bf = 65\]  

Now:  

\[03\times bf = 65\oplus bf\]  

Therefore:  

\[03\times bf = DA\]

## Page 6
4. Calculate the first output byte  

We now have:  

\[02\times d4 = B3\]  

and  

\[03\times bf = DA\]  

Therefore:  

\[b_0 = B3\oplus DA\oplus 5D\oplus 30\]  

Perform XOR step by step:  

B3 XOR DA = 69  

69 XOR 5D = 34  

34 XOR 30 = 04  

Therefore:  

\[b_0 = 04\]  

So the first element of our new column is 04.

## Page 7
5. Calculate the second output byteThe formula is:  

\[b_{1} = d4\oplus (02\times bf)\oplus (03\times 5d)\oplus 30\]  

We already know:  

\[02\times bf = 65\]  

Now calculate:  

\[03\times 5d\]  

First:  

\[02\times 5d\]  

Since:  

\[5d = 01011101\]  

left shift:  

\[10111010 = BA\]

## Page 8
0 5d=BA  

Thus:  

\[02\times 5d = BA\]  

Now:  

\[03\times 5d = BA\oplus 5D\]  

BA = 10111010 5D = 01011101 11100111  

Therefore:  

\[03\times 5d = E7\]  

Now:  

\[b_{1} = d4\oplus 65\oplus E7\oplus 30\]  

V1- 1- 1- 1- 1- 1- 1- 1  

D4 XOR 65 = B1  

B1 XOR E7 = 56  

56 XOR 30 = 66  

Therefore:  

\[b_{1} = 66\]

## Page 9
6. Calculate the third output byte  

\[b_{2} = d4\oplus bf\oplus (02\times 5d)\oplus (03\times 30)\]  

We already have:  

\[02\times 5d = BA\]  

Now:  

\[03\times 30 = (02\times 30)\oplus 30\]  

Since:  

\[30 = 00110000\]  

left shift:  

\[01100000 = 60\]  

No reduction is needed.  

Therefore:  

\[03\times 30 = 60\oplus 30 = 50\]  

Now:  

\[b_{2} = D4\oplus BF\oplus BA\oplus 50\]  

D4 XOR BF = 6B  

6B XOR BA = D1  

D1 XOR 50 = 81  

Therefore:

## Page 10
7. Calculate the fourth output byte  

\[b_{3} = (03\times d4)\oplus bf\oplus 5d\oplus (02\times 30)\]  

We already know:  

\[02\times 30 = 60\]  

Now:  

\[03\times d4 = (02\times d4)\oplus d4\]  

We calculated:  

\[02\times d4 = B3\]  

Therefore:  

\[03\times d4 = B3\oplus D4\]  

B3 = 10110011  

D4 = 11010100  

01100111  

Therefore:  

\[03\times d4 = 67\]  

Now:  

\[b_{3} = 67\oplus BF\oplus 5D\oplus 60\]  

67 XOR BF = D8  

D8 XOR 5D = 85  

85 XOR 60 = E5  

Therefore:  

\[b_{3} = E5\]

## Page 11
8. Final result for the first columnOur original column was:  

\[\left[ \begin{array}{c}D4\] \[BF\] \[5D\] \[30\]  

After MixColumns:  

This is the complete MixColumns operation for one column.  

What happens to the complete \(4\times 4\) matrix?  

You perform exactly the same calculation independently on each column.  

Original:  

After MixColumns:  

The key point is that columns do not interact with each other. Each of the four columns goes through the same \(\mathrm{GF}(2^8)\) calculation.

## Page 12
02 × x = left shift, then XOR with 1B if MSB was 1  

\[03\times x = (02\times x)\oplus x\]  

Addition in \(\mathrm{GF}(2^{8}) = \mathrm{XOR}\)  

So MixColumns looks mathematically complicated, but for hand calculation it mainly comes down to left shifts + conditional XOR with 1B + XORing the results.