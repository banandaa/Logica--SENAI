import random
import time

print('PAR OU ÍMPAR')
time.sleep(0.5)
print('Seja bem-vindo(a) ao jogo PAR OU ÍMPAR! Vamos começar?')
time.sleep(3)

opcao = ''
while opcao != '0':
    print(' ')
    print('[0] - Sair')
    print('[1] - Serei par.')
    print('[2] - Serei ímpar.')
    print(' ')
    time.sleep(1)
    opcao = input('Digite sua escolha: ')
    time.sleep(1)
    if opcao == '0':
        print(' ')
        print('...')
        break
    print(' ')
    numero = int(input('Agora digite um número de 1 à 10: '))
    print(' ')
    time.sleep(0.5)
    num_sorteado = random.randint (0, 10)
    soma = num_sorteado + numero
    print(num_sorteado)
    divisao = soma % 2
    if opcao == '1':
        if divisao == 0:
            print(' ')
            print('Parabéns! Você venceu')
            print(' ')
        if divisao > 0:
            print(' ')
            print('Você perdeu! :(')
            print(' ')
    elif opcao == '2':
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