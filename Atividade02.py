#12.  O  Cofre  Persistente:  Crie  uma  senha  secreta  (ex:  "dragao123").  Use  um  laço  while que  peça  a  senha  ao  usuário  repetidamente.  Enquanto  ele  errar,  mostre  "Senha incorreta, tente novamente!". Quando acertar, encerre o loop e mostre "Cofre Aberto!". 
senha_correta = "drago123"
senha = input("Digite a senha do cofre: ")
while senha != senha_correta:
  print("Senha incorreta, tente novamente!")
  senha = input("Digite a senha do cofre: ")
print("Cofre Aberto!")