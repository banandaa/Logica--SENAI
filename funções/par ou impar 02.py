
def solicitar_opcao():
    while True:
        try:
            opcao = int(input('Digite sua escolha: '))
            if opcao > 3 or opcao < 0:
                raise ValueError
            else:
                return opcao
        except ValueError:
            print("Escolha apenas as opções acima!!")
        
def solicitar_numero():
    while True:
        try:
            numero = int(input('Agora digite um número de 1 à 10: '))
            if numero > 10 or numero < 1:
                raise Exception
            else:
                 return numero
        except Exception:
            print("Digite apenas um número, que seja de 1 à 10!..")
        


import random
import time

print('PAR OU ÍMPAR')
time.sleep(0.5)
print('Seja bem-vindo(a) ao jogo PAR OU ÍMPAR! Vamos começar?')
time.sleep(2)

opcao = ''
while opcao != 0:
    print(' ')
    print('[0] - Sair')
    print('[1] - Serei par.')
    print('[2] - Serei ímpar.')
    print(' ')
    time.sleep(1)
    
    opcao = solicitar_opcao()
    
    if opcao == 0:
        print(' ')
        print('...')
        break
    print(' ')
    numero = solicitar_numero()
    
    print(' ')
    time.sleep(0.5)
    num_sorteado = random.randint (0, 10)
    soma = num_sorteado + numero
    print(num_sorteado)
    divisao = soma % 2
    if opcao == 1:
        if divisao == 0:
            print(' ')
            print('Parabéns! Você venceu')
            print(' ')
        if divisao > 0:
            print(' ')
            print('Você perdeu! :(')
            print(' ')
    elif opcao == 2:
        if divisao > 0:
            print(' ')
            print('Parabéns! Você venceu')
            print(' ')
        if divisao == 0:
            print(' ')
            print('Você perdeu! :(')
            print(' ')
    time.sleep(1)
    print('vamos tentar outra vez?')
    time.sleep(1)