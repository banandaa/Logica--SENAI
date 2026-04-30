
def solicitar_opcao():
    while True:
        try:
            opcao= int(input(f"Digite tua escolha(Ex: 3)..."))
            if opcao >= 8:
                raise Exception
            else:
                return opcao
        except Exception:
            print("Digite apenas números, que sejam de 0 a 8!")
    
    
def solicitar_nota():
    while True:
            try:
                adicionar = int(input(f"Adicione uma nota: "))
                if adicionar > 100:
                    raise ValueError
                else:
                    
                    print(f"A nota foi adicionada com sucesso.")
                break
            except ValueError:
                print("As notas devem ser apenas números menores que 100! ex:30,60..")
                
                
                
acima = 0
abaixo = 0

lista_notas=[]

print(f"Olá, seja bem-vindo(a)! ")

opcao = ''
while opcao != '0':
    print(f"O que deseja verificar?")

    print(' ')
    print('[1] - Adicionar uma nota')
    print('[2] - Quantidade de notas cadastradas')
    print('[3] - Notas em ordem crescente')
    print('[4] - Soma das Notas')
    print('[5] - Notas abaixo da média')
    print('[6] - Notas acima da média')
    print('[7] - Maior nota')
    print('[8] - Menor nota')
    print('[0]- Sair')
    
    opcao = solicitar_opcao()
    
    if opcao == 1:
        nota = solicitar_nota()
        lista_notas.append(nota)
        
#Erro de lógica:
#except Exception:
# print("As notas devem ser apenas números menores que 100! ex:30,60..")
#Erro da conversão:
#except ValueError:
#print("As notas devem ser apenas números menores que 100! ex:30,60..")
     
        
    elif opcao == 2:
        print(f"A notas cadastradas é/são {(lista_notas)}")
    
    elif opcao == 3:
        lista_notas.sort()
        print(f"AS notas em ordem crescente é: {lista_notas}")
        
    elif opcao == 4:
        soma_notas= sum(lista_notas) 
        print(f"A soma das notas é: {soma_notas}")
    elif opcao == 5:
        soma_notas = sum(lista_notas)
        quantidade = len(lista_notas)
        media =  soma_notas / quantidade
        print(f"A média das notas é de: {media}")
        print("")
        
    elif opcao == 6:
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
    
    elif opcao == 7:
        maior_nota=max(lista_notas)
        print(f"A maior nota adicionada é {maior_nota}")
    
    elif opcao == 8:
        menor_nota=min(lista_notas)
        print(f"A menor nota adicionada é {menor_nota}")
    
        
