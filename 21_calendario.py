import calendar
import os

os.system('cls')
while True:
    print("1 - Consultar calendário")
    print("2 - Sair do progama")
    opcao = input("Opção desejada: ").strip()
    os.system('cls')
    match opcao:
        case "1":
            ano = int(input("Ano desejado: "))
            mes = int(input("Mês desejado: "))

            os.system('cls')
            if mes <= 12 or mes >= 1:
                print(calendar.month(ano,mes))
            else:
                print("Mês inválido!")
                continue
        case "2":
            break