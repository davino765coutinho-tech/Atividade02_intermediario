#18.  O  Contador  de  Letras:  Peça  ao  usuário  para  digitar  uma  palavra  (ex: "abracadabra").  Use  um  for  letra  in  palavra:  para  imprimir  cada  letra  da  palavra  em uma linha separada, contando quantas letras 'a' existem nela. 
palavra = input("Digite uma palavra: ")
contador_a = 0
for letra in palavra:
  print(letra)
  if letra.lower() == "a":
    contador_a += 1
print(f"A letra 'a' aparece {contador_a} vezes.")