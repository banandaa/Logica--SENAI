import time
acima = 0
abaixo = 0

lista_notas=[]

print(f"Olá, seja bem-vindo(a)! ")

opcao = ''
while opcao != '0':
    print(f"O que deseja verificar?")

    print(' ')
    print('[1] - Adicionar uma nota')
    time.sleep(0.5)
    print('[2] - Quantidade de notas cadastradas')
    time.sleep(0.5)
    print('[3] - Notas em ordem crescente')
    time.sleep(0.5)
    print('[4] - Soma das Notas')
    time.sleep(0.5)
    print('[5] - Notas abaixo da média')
    time.sleep(0.5)
    print('[6] - Notas acima da média')
    time.sleep(0.5)
    print('[7] - Maior nota')
    time.sleep(0.5)
    print('[8] - Menor nota')
    time.sleep(0.5)
    print('[0]- Sair')
    time.sleep(0.5)
    opcao= input(f"Digite tua escolha(Ex: 3)...")
    
    if opcao == "1":
        adicionar=int(input(f"Adicione uma nota: "))
        lista_notas.append(adicionar)
        print(f"A nota foi adicionada com sucesso.")
    elif opcao == "2":
        print(f"A quantidade de notas cadastradas é {(lista_notas)}")
    elif opcao == "3":
        lista_notas.sort()
        print(f"AS notas em ordem crescente é: {lista_notas}")
    elif opcao == "4":
        soma_notas= sum(lista_notas) 
        print(f"A soma das notas é: {soma_notas}")
    elif opcao == "5":
        soma_notas = sum(lista_notas)
        quantidade = len(lista_notas)
        media =  soma_notas / quantidade
        print(f"A média das notas é de: {media}")
        print("")
        
    elif opcao == "6":
        soma_notas = sum(lista_notas)
        quantidade = len(lista_notas)
        media =  soma_notas / quantidade
        for lista_nota in lista_notas:
            if lista_nota > media:
                acima += 1
            elif lista_nota < media:
                abaixo += 1
                
        print(f"Você adicionou {acima} notas acima da média")
        print(f"Você adicionou {abaixo} notas abaixo da média")
    
    elif opcao == "7":
        maior_nota=max(lista_notas)
        print(f"A maior nota adicionada é {maior_nota}")
    
    elif opcao == "8":
        menor_nota=min(lista_notas)
        print(f"A menor nota adicionada é {menor_nota}")
    
        
