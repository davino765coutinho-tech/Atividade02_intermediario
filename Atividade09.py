#19.  A  Escada  de  Asteriscos:  Peça  um  número  N  ao  usuário.  Use  um  laço  for  para desenhar  uma  escada  no  terminal  usando  o  símbolo  *  (ex:  se  digitar  4,  imprime  *  na linha 1, ** na linha 2, *** na linha 3, **** na linha 4). 
n = int(input("Digite um número N: "))
for i in range(1, n + 1):
  print("*" * i)