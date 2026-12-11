import os


os.system("cls")

nome = input("Teu nome: ").strip().title()
idade = int(input("Tua idade: "))
idade_minima = 0
filme = None

os.system("cls")

while True:
    print("Sala 1 - Mamatrix - 12")
    print("Sala 2 - Clube da puta - 16 anos")
    print("Sala 3 - Piranhas do caribe - 14 anos")
    print("Sala 4 - O senhor dos anais - 18 anos")
    print("Sala 5 - Homem aranha: uma nova vadia - 16 anos")
    sala = input("Sala: ").strip()
    os.system("cls")
    match sala:
        case "1":
            filme = "Mamatrix"
            idade_minima = 12
        case "2":
            filme = "Clube da puta"
            idade_minima = 16
        case "3":
            filme = "Piranhas do caribe"
            idade_minima = 14
        case "4":
            filme = "O senhor dos anais"
            idade_minima = 18
        case "5":
            filme = "Homem aranha: uma nova vadia"
            idade_minima = 16
        case _:
            print("Sala inexistente")
            continue
    if idade >= idade_minima:
        print(f"Teu ingresso para {filme} tá liberado {nome}.🎟️")
        print("Obrigado por comprar na Skflix, bom filme!🎞️")
        break
    else:
        print(f"Ingresso para {filme} poribido para {nome}.")
        print("Favor escolher outro filme.")
        continue
