import os

usuario = {
    'nome': "sk",
    'idade': 19,
    'email': "sk@email.vom",
    'cpf': "400.289.22"
}
os.system("cls")

print(f"Nome: {usuario.get('nome')}")
print(f"Idade: {usuario.get('idade')}")
print(f"Email: {usuario.get('email')}") 
print(f"CPF: {usuario.get('cpf')}") 
