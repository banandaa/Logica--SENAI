#1-Como salvar dados/informações
#Usando variáveis
nome= 'Nanda'
salario= 1500.50

#2-Como solicitar informações
#Usando input
nome = input('digite seu nome') 
salario = float(input( ' Digite seu salário'))

#3-Como exibir informações
#Usando print
print(f'Seu nome é {nome} e seu salário é {salario}')

#4-Como fazer verificações
#Usando If  e Else
if salario > 1600:
       print('Salário maior que o mínimo')
else:
       print('Salário menor que o mínimo')
       
#5- Como solicitar informações complexas
#Usando um menu

print('Escolha seu sexo:')
print('1-Masculino')
print('Feminino')
sexo_escolha = input('Digite a opção desejada: ')

if sexo_escolha == '1' :
    sexo = 'Masculino'
elif sexo_escolha == '2' :
    sexo = 'feminino'
else:
        print('Opcão inválida')
        
        
   