#22.  O  Limite  de  Tentativas  (Segurança  Bancária):  Melhore  o  exercício  do  Cofre  (nº  12). Agora  o  usuário  tem  no  máximo  3  tentativas  para  acertar  a  senha.  Se  errar  as  3  vezes, o laço para e imprime "Cartão Bloqueado! Chamando os guardas!". 
senha_correta = "drago123"
tentativas = 3

while tentativas > 0:
  senha = input(f"Digite a senha (Tentativas restantes: {tentativas}): ")
  if senha == senha_correta:
    print("Cofre Aberto!")
    break
  else:
    print("Senha incorreta!")
    tentativas -= 1

if tentativas == 0:
  print("Cartão Bloqueado! Chamando os guardas!")