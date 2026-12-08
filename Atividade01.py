#11.  A  Tabuada  Mágica:  Peça  ao  usuário  para  digitar  um  número  inteiro.  Use  um  laço for  com  range(1,  11)  para  imprimir  a  tabuada  completa  desse  número  (ex:  5  x  1  =  5  até 5 x 10 = 50). 
num = int(input("Digite um número inteiro: "))
for i in range(1, 11):
  print(f"{num} x {i} = {num * i}")