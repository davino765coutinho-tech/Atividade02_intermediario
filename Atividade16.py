#26.  A  Sequência  de  Fibonacci:  A  famosa  sequência  matemática  da  natureza  (0,  1,  1, 2,  3,  5,  8,  13...),  onde  o  próximo  número  é  sempre  a  soma  dos  dois  anteriores.  Peça um número N e use um for para gerar os primeiros N termos dessa sequência. 
n = int(input("Quantos termos da sequência de Fibonacci deseja? "))
a, b = 0, 1

for _ in range(n):
  print(a, end=" ")
  a, b = b, a + b
print()