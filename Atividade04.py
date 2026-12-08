#14.  Somador  de  Moedas:  Peça  para  o  usuário  digitar  quantas  moedas  encontrou  em  5 baús  diferentes  (usando  um  for  de  5  voltas).  A  cada  volta,  some  o  valor  em  uma variável total_ouro e, no final, mostre a riqueza acumulada. 
total_ouro = 0
for i in range(1, 6):
  moedas = int(input(f"Quantas moedas encontrou no baú {i}? "))
  total_ouro += moedas
print(f"Riqueza acumulada total: {total_ouro} moedas.")