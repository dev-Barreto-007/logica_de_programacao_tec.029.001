import os
import time
nome = input("Informe seu nome: ")
idade = int(input("Informe sua idade: "))
while True:
    os.system('cls')

    print("=============FILMES DISPONIVEIS=============")
    print("1 - mamatrix - sala 1")
    print("Não recomendado para menores de 14 anos")
    print("2 - clube da puta - sala 2")
    print("Livre para todos os publicos acima de 16 anos ")
    print("3 - piranhas do caribe - sala 3")
    print("Não recomendado para menores de 14 anos")
    print("4 - homem aranha uma nova vadia - sala 4")
    print("Não recomendado para menores de 16 anos")
    print(" 5 - o anel do Lanterna Verde não acende, ele só pisca - sala 5")
    print("Não recomendado para menores de 14 anos")
    filme = input('Informe qual filme você quer assistir: ')

    os.system('cls')

    try:
        os.system('cls')
        match filme:
            case '1':
               if idade >= 18:
                   print("O filme escolhido é mamatrix na sala 1")
                   time.sleep(1)
                   break
               else:
                 print("Não tem idade mínima para ver o filme")
                 time.sleep(2)
                 os.system('cls')
                 continue
            case '2':
                if idade > 0:
                    print("O filme escolhido foi o clube da puta na sala 2")
                    time.sleep(1)
                else:
                    print("Não foi possivel escolher o filme")
                    time.sleep(1)
                    continue
            case '3':
                if idade >= 6:
                    print("O filme escolhido foi o piranhas do caribe na sala 3")
                else: 
                    print("Não tem idade minima para ver o filme")
                    time.sleep(1)
                    continue
            case '4':
                if idade >= 16:
                    print("O filme escolhido é homem aranha uma nova vadia na sala 4") 
                    time.sleep(1)
                    break
                else:
                    print("Não tem idade mínima para ver o filme")
                    time.sleep(1)
                    continue
            case '5':
                if idade >= 12:
                    print("O filme escolhido foi o o anel do Lanterna Verde não acende, ele só pisca na sala 5")
                else:
                    print("Não tem idade mínima para ver o filme")
                    time.sleep(1)
                    continue
            case _:
                print("Opção invalida")
    except Exception as e:
        print("Não foi possivel escolher o Filme. {e}")
        continue



