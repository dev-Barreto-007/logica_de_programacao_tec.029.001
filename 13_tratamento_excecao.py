try:
    n1 = int(input("número inteiro: "))
    print(f"Número informado foi: {n1}")
except Exception as e:
  print(f"Não foi possível Verificar o número.{e}")