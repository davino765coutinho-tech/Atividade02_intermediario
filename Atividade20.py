#30.  O  DESAFIO  DO  CHEFÃO  (O  Simulador  de  Fliperama):  Crie  um  sistema  completo de máquina de fliperama usando while True:. O jogador começa com 5 fichas. A  cada  rodada,  o  menu  pergunta:  1  -  Jogar  Corrida  (custa  1  ficha),  2  -  Jogar Luta (custa 2 fichas), 3 - Comprar mais fichas, 4 - Sair. O  sistema  deve  impedir  o  jogador  de  jogar  se  ele  não  tiver  fichas  suficientes para aquela máquina (if). Quando  o  jogador  escolher  jogar,  rode  um  mini-loop  for  de  3  segundos ("Jogando...  Fase  1...  Fase  2...  Fase  3!")  antes  de  voltar  ao  menu  principal.  O programa  só  encerra  se  ele  escolher  4  ou  se  as  fichas  zerarem  e  ele  não quiser comprar mais! 
fichas = 5

while True:
  print(f"\n--- FLIPERAMA (Fichas: {fichas}) ---")
  print("1 - Jogar Corrida (custa 1 ficha)")
  print("2 - Jogar Luta (custa 2 fichas)")
  print("3 - Comprar mais fichas")
  print("4 - Sair")

  opcao = input("Escolha uma opção: ")

  if opcao == "1":
    if fichas >= 1:
      fichas -= 1
      print("\n Jogando Corrida...")
      print("Jogando... Fase 1... Fase 2... Fase 3!")
    else:
      print(" Fichas insuficientes!")

  elif opcao == "2":
    if fichas >= 2:
      fichas -= 2
      print("\n Jogando Luta...")
      print("Jogando... Fase 1... Fase 2... Fase 3!")
    else:
      print(" Fichas insuficientes!")

  elif opcao == "3":
    qtd = int(input("Quantas fichas deseja comprar? "))
    fichas += qtd
    print(f"✅ Compra realizada! Total: {fichas} fichas.")

  elif opcao == "4":
    print("Saindo do fliperama. Até mais!")
    break
  else:
    print("Opção inválida!")

  if fichas == 0:
    print("\n Suas fichas acabaram!")
    continuar = input("Deseja comprar mais fichas? (s/n): ").strip().lower()
    if continuar == "s":
      qtd = int(input("Quantas fichas deseja comprar? "))
      fichas += qtd
    else:
      print("Fim de jogo por falta de fichas.")
      break