import os
import time


try:
    os.system("cls")
    n = int(input("um número inteiro: "))
    
    while n > 0:
        os.system("cls")
        print(f"{n}...")
        n -= 1
        time.sleep(1)
        print(f"BOOM !!!! 💣")
except Exception as e:
    print(f"Não foi possível iniciar o contador. {e}.")