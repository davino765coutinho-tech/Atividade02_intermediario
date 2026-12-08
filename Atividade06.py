#16.  A  Barra  de  Stamina  (Energia):  O  herói  começa  com  energia  =  100.  Crie  um  while que  rode  enquanto  a  energia  for  maior  que  0.  A  cada  volta,  pergunte  se  o  herói  quer "correr"  (gasta  20  de  energia)  ou  "pular"  (gasta  15  de  energia).  Quando  a  energia acabar, mostre "O herói desmaiou de cansaço!". 
energia = 100
while energia > 0:
  print(f"\nEnergia atual: {energia}")
  acao = input("O herói quer 'correr' ou 'pular'? ").strip().lower()
  if acao == "correr":
    energia -= 20
  elif acao == "pular":
    energia -= 15
  else:
    print("Ação inválida!")
print("O herói desmaiou de cansaço!")