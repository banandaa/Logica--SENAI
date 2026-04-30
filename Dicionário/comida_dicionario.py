import time

print("Agora adicione algumas comidas..")

lista_comida = []
opcao = " "
while opcao != "0" :
    print(f"Escolha a opção a seguir:")
    print(" ")
    time.sleep(0.5)
    print("[1] - Adicionar uma comida")
    time.sleep(0.5)
    print("[2] - Listar todas as comidas adicionadas")
    time.sleep(0.5)
    print("[3] - Quantidade de  comidas adicionadas")
    time.sleep(0.5)
    print("[4] - Sair")
    
    
    opcao = input(f"Digite sua escolha(ex:3) ")
    
    if opcao == "1" :
        comida1 = {}
        time.sleep(0.5)
        comida1["categoria"] = input("Digite qual é sua comida(ex:lasanha): ")
        comida1["cor"] = input("Digite a cor da comida (ex: branco) : ")
        comida1["ingredientes"] = input("Digite os ingredientes da comida (ex: farinha,agua...) : ")
        comida1["tamanho"] = input("Digite o tamanho da comida da comida (ex: pequeno ou grande) : ")
        time.sleep(0.5)
        lista_comida.append(comida1)
        time.sleep(0.5)
        comida1 = {}
        print(f"A comida foi adicionada com sucesso.")
           
    elif opcao == "2" :
        for comida in lista_comida :
            for chave, valor in comida.items():
                print(f"{chave}-{valor}")
                time.sleep(1)
    elif opcao == "3" :
        quantidade = len(lista_comida)
        time.sleep(1)
        print(f"A quantidade de comidas adicionadas é {quantidade}")
        print(" ")  
        
    elif opcao == "4" :
        print("Obrigada! Saindo..")
        break
        
    

