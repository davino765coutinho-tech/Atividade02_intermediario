#27.  O  Elevador  Inteligente:  Um  prédio  tem  10  andares.  O  elevador  começa  no  andar  0. Crie  um  menu  em  while  perguntando  para  qual  andar  o  usuário  quer  ir  (ou  -1  para sair).  Use  um  laço  for  interno  para  simular  o  elevador  passando  andar  por  andar (subindo ou descendo) até chegar no destino escolhido! 
andar_atual = 0
andar_destino = int(input(f"Você está no andar {andar_atual}. Para qual andar quer ir? (-1 para sair): "))

while andar_destino != -1:
  if andar_destino < 0 or andar_destino > 10:
    print("Andar inválido! O prédio tem de 0 a 10 andares.")
  elif andar_destino > andar_atual:
    print("Subindo...")
    for a in range(andar_atual + 1, andar_destino + 1):
      print(f"Passando pelo andar {a}")
    andar_atual = andar_destino
  elif andar_destino < andar_atual:
    print("Descendo...")
    for a in range(andar_atual - 1, andar_destino - 1, -1):
      print(f"Passando pelo andar {a}")
    andar_atual = andar_destino
  else:
    print("Você já está nesse andar!")
    
  andar_destino = int(input(f"\nVocê está no andar {andar_atual}. Para qual andar quer ir? (-1 para sair): "))

print("Elevador encerrado.")