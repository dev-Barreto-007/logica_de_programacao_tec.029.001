import os


usuarios = [
    {   
        'nome': "sk",
        'idade': 19
    },
    {
        'nome': "zé",
        'idade': 50
    },
    {
    'nome': "kevin",
    'idade': 21
    }
]

os.system("cls")

for usuario in usuarios:
    for chave, valor in usuario.items():
        print(f"{chave.capitalize()}: {valor}")
    print(f"\n{'-'*40}\n")