#20.  O  Caixa  de  Supermercado:  Crie  um  programa  que  pede  o  preço  de  vários produtos  usando  while.  O  caixa  continua  somando  os  preços  até  que  o  operador  digite 0 (zero). Quando digitar 0, o loop para e mostra o valor total da compra. 
total_compra = 0
preco = float(input("Digite o preço do produto (0 para sair): "))
while preco != 0:
  total_compra += preco
  preco = float(input("Digite o próximo preço (0 para sair): "))
print(f"Valor total da compra: R$ {total_compra:.2f}")