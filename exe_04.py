import os

nomes = []

os.system("cls")

while True:
    print("1 -  Novo nome ")
    print("2 -   exibir lista ")
    print("3 -  Sair do progarama ")
    opcao = input("Opção desejada: ").strip()
    os.system('cls')
    match opcao:
        case '1':
            nome = input("Novo nome: ").strip().title()
            nomes.append(nome)

            os.system("cls")

            print("Nome cadastrado com sucesso!")
            continue
        case '2':
            nomes.sort()
            for i, nome in enumerate(nomes, start=1):
                print(f"{i}° nome: {nome}")
            continue
        case '3':
            break
        case _:
            print("Opção inválida.")
            continue