#17.  Validador  de  Nota  Escolar:  Peça  ao  professor  para  digitar  uma  nota  de  0  a  10. Enquanto  ele  digitar  um  número  inválido  (menor  que  0  ou  maior  que  10),  o  while  deve prender o programa pedindo uma nota válida. 
nota = float(input("Digite a nota do aluno (0 a 10): "))
while nota < 0 or nota > 10:
  print("Nota inválida!")
  nota = float(input("Digite uma nota válida (0 a 10): "))
print(f"Nota registrada com sucesso: {nota}")