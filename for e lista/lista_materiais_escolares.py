import time

#1-Criar uma lista com 5 objetos
#Uso de colchetes [].

time.sleep(1)

Objetos= ["Lápis","Borracha","Lapiseira","Corretivo","Tesoura"]

print(f"Foi criada uma lista com cinco objetos:")
time.sleep(1)

print(Objetos)

time.sleep(1)

#2-Adicionar mais um objeto ao final da lista
#Uso do append()
#obj-input ("Digite um objeto: ")
#Objetos.append(obj)

print(" ")

print(f"O Objeto Caneta foi adicionado na lista")

time.sleep(1)

Objetos.append("Caneta")

#3-Acesar o objeto que está a segunda opção e exibi-lo
#Colocar [] e o número da posição.Uso do print para exibir

print(" ")

Objetos[1]
print(f"O segundo item da lista é {Objetos[1]}")

time.sleep(1)

#4-Remover um objeto da lista e exibi-lo
#Uso do remove
#Para remover um objeto que eu não sei uso pop

print(" ")

Objetos.remove("Borracha")

print(f"O item Borracha foi removido")

time.sleep(1)

#5-Exibir o tamanha da lista
#Uso do len

print(" ")

print(f"O número de objetos na lista é de {len(Objetos)}")

time.sleep(1)

#6-Mostre todos os itens
#Uso do for

print(" ")

print("A ordem da lista é:")
time.sleep(0.5)
for Objeto in Objetos:
    time.sleep(0.5)
    print(Objeto)



#7-Verificar se o item 'cadeira' está na lista, se tiver terá que remover, se não tiver terá que adicionar
#Uso do if e else

print(" ")
time.sleep(1)
print(f"Foi adicionado mais um objeto na lista:")
time.sleep(1)
if "Cadeira" in Objetos:
    Objetos.remove("Cadeira")
else:
    Objetos.append("Cadeira")
   


#8-Ordenar a lista em ordem alfabética, exibir o antes e o depois
#Uso do .sort()
#Exemplo-print(f"Antes:{Objetos}")
#Objetos.sort()
#print(f"Depois:{Objetos}")
#Objetos.sort(reverse=True)
#print(f"Decrescente:{Objetos}")
    
print(" ")

for Objeto in Objetos:
    print(Objeto)
    time.sleep(0.5)
Objetos.sort()
time.sleep(1)
print(" ")


print(f"A lista ordenada em ordem alfabética é:")
time.sleep(1)
print(Objetos)

time.sleep(1)

#9- Exibir o primeiro e o último número e acessar eles

print(" ")

print(f"O primeiro objeto da lista é:{Objetos[0]}")
time.sleep(1)
print(f"O último objeto da lista é: {Objetos[5]}")

time.sleep(1)

#10-Limpar toda a lista
#Uso do clear

print(" ")

Objetos.clear()
print(f"A lista foi totalmente limpa!")

time.sleep(1)




    

