#Como criar uma função
#Estrutura
#def nome() :

def exibir_saudacao () :
        print('Bom dia')
        
def solicitar_nome () :
        nome = input('Digite seu nome:')
        return nome
    
#vamos usar o return quando precisar utilizar aquela informação 
def somar() :
        num1 =float (input('Digite um número'))
        num2= float(input('Digite outro número'))
        resultado= num1  + num2
        return resultado
#Não preciso usar o return quando preciso apenas informar
def exibir_soma() :
        num1 =float (input('Digite um número'))
        num2= float(input('Digite outro número'))
        resultado= num1  + num2
        print(f'O resultado da soma é {resultado}')
        
 #Usamos parametros para informar valores externos
#Usamos a virgula para separar os parametros
def somar( num1, num2) :
    resultado = num1 + num2
    return resultado
n1= float(input('Digite um número') )
n2= float(input('Digite outro número'))


# exibir_saudacao()

#print (solicitar_nome())

#print(somar())

#exibir_soma()

print (somar(230000, 890333))
       
print(somar(n1, n2))