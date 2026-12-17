import os


nomes = []

os.system("cls")
while True:
    print("1 - Nome e exibir lista")
    print("2 - Sair")
    opcao = input("Opção desejada: ").strip()
    os.system("cls")
    match opcao:
        case "1":
            novo_nome = input("Novo nome: ").strip().title()
            nomes.append(novo_nome)
            os.system("cls")
            print("Novo nome cadastrado com sucesso.")
            nomes.sort()
            for nome in nomes:
                print(nome)
            continue
        case "2":
            break
        case _:
            print("Opção inválida")
            continue