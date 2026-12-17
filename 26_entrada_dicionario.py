import os


usuario = {}

os.system("cls")
usuario['nome'] = input("Nome: ").strip().title()
usuario['idade'] = int(input("Idade: "))
usuario['email'] = input("E-mail: ").strip().lower()
usuario['cpf'] = input("CPF: ").strip()
usuario['telefone'] = input("Telefone: ").strip()

for chave, valor in usuario.items():
    print(f"{chave.capitalize()}: {valor}")