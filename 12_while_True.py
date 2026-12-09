while True:
    print("1 - Calcular média de aluno")
    print("2 - Sair do progama")
    opcao = input('Opcao desejada: ').strip()
    
    match opcao:
            case '1':
                aluno = input('Digite o nome do aluno: ').strip().title()
                nota1 = int(input('Informe a 1º nota: '))
                nota2 = int(input('Informe a 2º nota: '))
                media = (nota1+nota2)/2

                print(f'Media de {aluno} é {media:.2f}')

                if media >= 7:
                     print(f'{aluno} está aprovado.')
                else:
                     print(f'{aluno} está aprovado')
                continue
            case '2':
              print('Programa encerrado')
              break
            case _:
              print('Opção inválida. ')
              continue
    