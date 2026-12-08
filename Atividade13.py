#23.  Adivinhe  o  Número  Secreto  (Quente  ou  Frio):  Defina  um  número  secreto  no  código (ex:  42).  Crie  um  while  onde  o  jogador  tenta  adivinhar.  Se  o  chute  for  maior  que  42, diga  "Chutou  alto!  Tente  um  menor.".  Se  for  menor,  diga  "Chutou  baixo!  Tente  um maior.". Conte quantas tentativas ele precisou até acertar! 
secreto = 42
tentativas = 0
chute = int(input("Adivinhe o número secreto: "))
tentativas += 1

while chute != secreto:
  if chute > secreto:
    print("Chutou alto! Tente um menor.")
  else:
    print("Chutou baixo! Tente um maior.")
  chute = int(input("Tente novamente: "))
  tentativas += 1

print(f"Parabéns! Você acertou em {tentativas} tentativas.")